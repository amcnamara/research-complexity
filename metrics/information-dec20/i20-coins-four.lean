import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

/-! Entropy bounds in bits. l = log₂ 3. The analytic inputs are the
single-support entropy bound and the two normalized chain inequalities. -/
namespace FourCoins

def cap (l : ℝ) (k : ℕ) := if k ≤ 1 then (0 : ℝ) else if k = 2 then 1 else l

theorem disjoint_bound {l x z : ℝ} (lo : 1 ≤ l) (hi : l ≤ 2)
    (s t : Finset (Fin 4)) (hs : s.Nonempty) (ht : t.Nonempty)
    (dis : Disjoint s t)
    (hx : x ≤ cap l s.card) (hz : z ≤ cap l t.card) :
    x + (l - 1) * z ≤ l := by
  have lim : s.card + t.card ≤ 4 := by
    rw [← Finset.card_union_of_disjoint dis]
    simpa using Finset.card_le_univ (s ∪ t)
  have sp := Finset.card_pos.mpr hs
  have tp := Finset.card_pos.mpr ht
  have weight : 0 ≤ l - 1 := sub_nonneg.mpr lo
  apply (add_le_add hx (mul_le_mul_of_nonneg_left hz weight)).trans
  unfold cap
  split_ifs <;> first | omega | nlinarith [mul_nonneg (show 0 ≤ l by linarith) (sub_nonneg.mpr hi)]

/-- r is the communication rate, j the conditional message entropy rate,
e the entropy on erasures per input site, s the seed rate. u and v carry
the two continuity losses. -/
theorem combine {l r j e s u v : ℝ} (lo : 1 ≤ l) (hi : l ≤ 2)
    (hj : 0 ≤ j) (he : 0 ≤ e)
    (info : 2/3 * (2 - l) + j + (l - 1) * e ≤ r + u)
    (report : (2 - l)/3 ≤ s + j + e + v) :
    2/3 * (2 - l) + (l - 1) * max 0 ((2 - l)/3 - s - v) ≤ r + u := by
  have h : max 0 ((2 - l)/3 - s - v) ≤ j + e :=
    max_le (by linarith) (by linarith)
  have hw := mul_le_mul_of_nonneg_left h (sub_nonneg.mpr lo)
  nlinarith [mul_nonneg hj (sub_nonneg.mpr hi)]

#print axioms disjoint_bound
#print axioms combine
end FourCoins
