import pytest
import imaging.insidepaint as mod

CASES = [
    ("inp_focus_regist", (1,)),
    ("inp_distort_depth", (1,)),
    ("inp_glare_polar", (1,)),
    ("inp_wb_sequence", (1,)),
    ("inp_feature_loop", (1,)),
    ("inp_frame_order", (1,)),
    ("load_insidepaint", (1,)),
    ("build_insidepaint", (1,)),
    ("render_insidepaint", (1,)),
    ("validate_insidepaint", (1,)),
    ("metrics_insidepaint", (1,)),
    ("audit_insidepaint", (1,)),
    ("fallback_insidepaint", (1,)),
    ("determinism_insidepaint", (1,)),
    ("replay_insidepaint", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
