from __future__ import annotations

import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QMetaObject, QUrl  # noqa: E402
from PySide6.QtGui import QGuiApplication  # noqa: E402
from PySide6.QtQml import QQmlComponent, QQmlEngine  # noqa: E402


def test_failed_batch_item_label_and_retry_use_nested_item_model() -> None:
    app = QGuiApplication.instance() or QGuiApplication([])
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    qml_dir = Path(__file__).resolve().parents[1] / "src" / "voxweave" / "qml"
    component.setData(
        b'''import QtQuick
import "." as Vox
Item {
    id: harness
    width: 900; height: 800
    property string capturedId: ""
    property string capturedVariant: ""
    QtObject {
        id: stub
        property string language: "en"
        property QtObject activity: QtObject { property var busyKeys: [] }
        property QtObject batchRules: QtObject {
            property bool loading: false
            signal ruleSaved()
            function refresh() {}
            function retryItem(itemId, variant) {
                harness.capturedId = itemId
                harness.capturedVariant = variant.name
            }
        }
        property QtObject media: QtObject { function localPath(url) { return String(url) } }
        function text(language, key) { return key }
    }
    Vox.BatchPage {
        anchors.fill: parent
        bridge: stub
        theme: Vox.Theme {}
        batches: [{id: "parent-rule", state: "ready", model_id: "model", watch_enabled: false,
            input_root: "input", output_root: "output", preset_name: "parent-preset",
            item_counts: {failed: 1}, items: [
                {id: "child-item", state: "failed", source_path: "child.wav",
                    error: "failed-child", variant: {name: "child-variant"}},
                {id: "other-item", state: "completed", source_path: "other.wav"}]}]
    }
}''',
        QUrl.fromLocalFile(str(qml_dir / "_test_harness.qml")),
    )
    root = component.create()
    assert root is not None, [error.toString() for error in component.errors()]
    app.processEvents()

    def walk_items(item):
        yield item
        for child in item.childItems():
            yield from walk_items(child)

    try:
        labeled = [
            (item, item.property("text"))
            for item in walk_items(root)
            if item.metaObject().indexOfProperty("text") >= 0
        ]
        assert any(text == "child.wav · failed-child" for _, text in labeled)
        assert not any(text == "other.wav" for _, text in labeled)
        retry_buttons = [
            item for item, text in labeled
            if text == "Retry item" and item.metaObject().indexOfMethod("click()") >= 0
        ]
        assert len(retry_buttons) == 1
        assert QMetaObject.invokeMethod(retry_buttons[0], "click")
        assert root.property("capturedId") == "child-item"
        assert root.property("capturedVariant") == "child-variant"
    finally:
        root.deleteLater()
        app.processEvents()
