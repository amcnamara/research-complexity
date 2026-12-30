import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith

namespace CommonCorrections

/-- A single level admits both possible orientations precisely at
    equality, hence p+1 codes for a pivot with p levels. -/
def encode (_l j : ℕ) (before : Bool) := if before then j else j+1

theorem pivot_code (p l j k : ℕ) (b c : Bool) (jlt : j < p)
    (hb : if b then j ≤ l else l ≤ j) (hc : if c then k ≤ l else l ≤ k)
    (eq : encode l j b = encode l k c) :
    encode l j b < p+1 ∧ j = k ∧ b = c := by
  cases b <;> cases c <;> simp [encode] at * <;> omega

/-- Once the bit is prescribed, at most M levels remain. -/
theorem rest_code (p l j M : ℕ) (b : Bool)
    (left : l+1 ≤ M) (right : p-l ≤ M) (jlt : j < p)
    (hb : if b then j ≤ l else l ≤ j) :
    (if b then j else j-l) < M := by
  cases b <;> simp at * <;> omega

/-- Counting via the product of pivot and residual codes. -/
theorem cap {Ω : Type} [Fintype Ω] {p M r c : ℕ}
    (a : Ω → Fin r → Fin (p+1)) (b : Ω → Fin c → Fin M)
    (sep : ∀ u v, a u = a v → b u = b v → u = v) :
    Fintype.card Ω ≤ (p+1)^r * M^c := by
  have h : Function.Injective (fun x => (a x,b x)) := by
    intro u v eq
    exact sep _ _ (congrArg Prod.fst eq) (congrArg Prod.snd eq)
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective _ h

/-- The two primary branch cancellations in unscaled weights. -/
theorem match_score (w s : ℝ) :
    (-w)*s + w*s = 0 ∧ -w+w = 0 := by constructor <;> linarith

/-- Prices are split using a free linear coordinate. The second
    upper bound is used when the scale is negative. -/
theorem guard (scale value P C u t : ℝ) (hi : value ≤ P)
    (lo : P-C ≤ value) (box : t ≤ u) :
    value*scale+t ≤ P*scale + C*max 0 (-scale) + u := by
  rcases le_total 0 scale with h|h
  · rw [max_eq_left (by linarith : -scale ≤ 0)]
    nlinarith [mul_le_mul_of_nonneg_right hi h]
  · rw [max_eq_right (by linarith : 0 ≤ -scale)]
    nlinarith [mul_le_mul_of_nonpos_right lo h]

#print axioms pivot_code
#print axioms rest_code
#print axioms cap
#print axioms match_score
#print axioms guard
end CommonCorrections
