from roboflow import Roboflow
rf = Roboflow(api_key="oipEi0Uk38Ikj24f6ZWb")
project = rf.workspace("nahars-workspace").project("fod-industrial-safety")
# This forces the download into a clean folder named 'datasets'
dataset = project.version(1).download("yolov8", location="datasets")