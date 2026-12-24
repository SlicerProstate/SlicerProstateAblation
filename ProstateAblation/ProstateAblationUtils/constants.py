import slicer

class ProstateAblationConstants(object):

  MODULE_NAME = "ProstateAblation"

  INTRAOP_SAMPLE_DATA_URL = 'https://github.com/SlicerProstate/SliceTracker/releases/download/test-data/Intraop-deid.zip'

  JSON_FILENAME = "results.json"

  LAYOUT_RED_SLICE_ONLY = slicer.vtkMRMLLayoutNode.SlicerLayoutOneUpRedSliceView
  LAYOUT_FOUR_UP = slicer.vtkMRMLLayoutNode.SlicerLayoutFourUpView
  LAYOUT_SIDE_BY_SIDE = slicer.vtkMRMLLayoutNode.SlicerLayoutSideBySideView
  ALLOWED_LAYOUTS = [LAYOUT_SIDE_BY_SIDE, LAYOUT_FOUR_UP, LAYOUT_RED_SLICE_ONLY]

  ZFrame_INSTRUCTION_STEPS = {1: "Scroll to ZFrame center and click outside of its upper left corner to set first ROI corner",
                              2: "Click outside of lower right ZFrame corner to set opposite ROI corner"}
