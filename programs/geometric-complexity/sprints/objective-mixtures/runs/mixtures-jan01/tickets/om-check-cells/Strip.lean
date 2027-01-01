import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Implications for all nonnegative decompositions, including those that
use none of the advertised atoms of the previous decomposition. -/
namespace CellReview
open Finset

/-- The price minimum at a winner forces all positive weights in an
attaining representation onto pure contacts of that winner. -/
theorem face {I : Type*} [Fintype I] (w h v : I → ℝ)
    (pos : ∀ i, 0 ≤ w i) (valid : ∀ i, v i ≤ h i)
    (sharp : ∑ i, w i*h i = ∑ i, w i*v i) :
    ∀ i, 0 < w i → h i = v i := by
  have z : ∑ i, w i*(h i-v i) = 0 := by
    simp_rw [mul_sub]
    rw [sum_sub_distrib,sharp,sub_self]
  have all := (sum_eq_zero_iff_of_nonneg (fun i _ =>
    mul_nonneg (pos i) (sub_nonneg.mpr (valid i)))).mp z
  intro i hi
  exact sub_eq_zero.mp ((mul_eq_zero.mp (all i (mem_univ _))).resolve_left hi.ne')

/-- If the fresh-corner contribution has odd mass z on each odd corner,
returning z to the input changes the old cost and token mass as shown.
The six constraints are local edge readings, and the fixed three heights
are summed in bg. -/
theorem strip (x y w a b c z old bg odd input t : ℝ)
    (ab : a+z = 1) (bb : b+z = 1) (cb : c+z = 1)
    (ax : x+a = 1) (by' : y+b = 1) (cw : w+c = 1)
    (token : t = z ∨ t = x ∨ t = y ∨ t = w) :
    t = z ∧ a = 1-t ∧ b = 1-t ∧ c = 1-t ∧ x = t ∧ y = t ∧ w = t ∧
    old + (1-z)*bg + z*odd = (old + z*input) + bg - t*(input+bg-odd) := by
  have eq : t = z := by rcases token with h|h|h|h <;> linarith
  subst t
  refine ⟨rfl,by linarith,by linarith,by linarith,by linarith,by linarith,by linarith,?_⟩
  ring

/-- repr i u c records existence of a decomposition at stage i with
u mass on the current token and total pure height c. Unavailability
forces the exact sum of preceding backgrounds, for every representation. -/
theorem blocked (n : ℕ) (repr : ℕ → ℝ → ℝ → Prop)
    (bg gain : ℕ → ℝ) (base : ℝ)
    (start : ∀ u c, repr 0 u c → u = 0 ∧ base ≤ c)
    (back : ∀ i < n, ∀ u c, repr (i+1) u c →
      0 ≤ u ∧ ∃ v b, repr i v b ∧ u ≤ v ∧ c = b + bg i - u*gain i) :
    ∀ u c, repr n u c → u = 0 ∧ base + ∑ i ∈ range n, bg i ≤ c := by
  induction n with
  | zero => simpa using start
  | succ n ih =>
    intro u c huv
    obtain ⟨hu,v,b,hb,le,eq⟩ := back n (by omega) u c huv
    obtain ⟨hv,lo⟩ := ih (fun i hi => back i (by omega)) v b hb
    have hz : u = 0 := by linarith
    rw [sum_range_succ]
    rw [hz] at eq
    exact ⟨hz,by linarith⟩

#print axioms face
#print axioms strip
#print axioms blocked

end CellReview
