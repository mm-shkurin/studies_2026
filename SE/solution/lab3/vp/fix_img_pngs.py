"""Rebuild lab3/img from readable PlantUML PNGs (opaque white RGB)."""
from pathlib import Path

from PIL import Image

diagrams = Path(__file__).resolve().parents[1] / "diagrams"
img = Path(__file__).resolve().parents[1] / "img"

mapping = {
    "01_classes_with_analysis_operations.png": "01_операции_классов_анализа.png",
    "02_classes_with_attributes_and_operations.png": "02_атрибуты_и_операции.png",
    "03_entity_classes_specialization.png": "03_специализация_сущностей.png",
    "04_association_classes_driver_availability.png": "04_класс_ассоциация_доступности.png",
    "05_full_vopc_class_diagram.png": "05_полная_VOPC.png",
    "06_logical_view_layers_architecture.png": "06_логические_слои.png",
    "07_subsystem_dependencies.png": "07_зависимости_подсистем.png",
    "08_subsystem_interface_classes.png": "08_интерфейс_каталога_флота.png",
    "09_subsystem_get_drivers_sequence.png": "09_чтение_каталога_последовательность.png",
    "10_subsystem_initialize_sequence.png": "10_инициализация_каталога.png",
    "11_deployment_taxi_system.png": "11_развёртывание.png",
}

for src_name, dst_name in mapping.items():
    src = diagrams / src_name
    dst = img / dst_name
    im = Image.open(src).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    composed = Image.alpha_composite(bg, im).convert("RGB")
    composed.save(dst, "PNG")
    print(f"ok {dst_name} {composed.size} mode={composed.mode}")

print("done")
