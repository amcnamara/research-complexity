import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic at the last two interfaces.  The existence of the paths
and the partition, and the circuit predicates, are proved by hand. -/
namespace Direct.Final

theorem path_cut {u h w α : ℚ} (hw : 0 ≤ w) (ha : 0 < α)
    (bound : α * min (u-w) h ≤ 4*w) :
    α * min u h ≤ (4+α)*w := by
  have m : min u h ≤ min (u-w) h + w := by
    rw [← sub_le_iff_le_add]
    exact le_min (by linarith [min_le_left u h])
      (by linarith [min_le_right u h])
  calc
    α * min u h ≤ α * (min (u-w) h + w) := mul_le_mul_of_nonneg_left m ha.le
    _ = α * min (u-w) h + α*w := by ring
    _ ≤ 4*w + α*w := by linarith
    _ = _ := by ring

/-- For an ordered host the first two terms together cost at most
one ten-millionth of v.  Here x stands for Delta times ell. -/
theorem count (v r x ell guest D : ℕ) (big : 1000000000 ≤ v)
    (core : 5*r ≤ 4*v) (cycles : 1000*x ≤ r)
    (d : 1099511627776*ell ≤ x)
    (tiny : 10000000*guest ≤ v)
    (cost : D ≤ guest + x + 6*ell + 40) :
    1000000*D ≤ 801*v := by omega

theorem rounds (v D : ℕ) (big : 1000000000 ≤ v)
    (rate : 1000000*D ≤ 801*v) :
    65536*(D+1) ≤ 4*(16*v) ∧ 131072*(D+1) ≤ 7*(16*v) ∧
    3*131072*(D+1) ≤ 4*5*(16*v) := by omega

/-- h = 9.  Every interval with width at least h starts too near
the end for the test. All preceding intervals cover at most h-1 each. -/
theorem width (u D w : ℕ) (fits : u + w ≤ D + 1)
    (no_test : 9 ≤ w → D < u + 9) :
    w ≤ 9 ∧ (u + w ≤ D → w ≤ 8) := by omega

#print axioms path_cut
#print axioms count
#print axioms rounds
#print axioms width
end Direct.Final
