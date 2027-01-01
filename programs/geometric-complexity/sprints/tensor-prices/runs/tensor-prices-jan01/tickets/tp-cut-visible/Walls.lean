import Mathlib.Data.Fintype.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Visible

variable {I : Type} [Fintype I]

-- u and v evaluate two independent forms at one common normal of an
-- edge. This normal can be chosen so that they do not both vanish.
def Shared (n : ℕ) (t : I → ℝ) (pos : ℕ → I → Prop) : Prop :=
  ∀ k, k < n → ∃ u v : ℝ, (u ≠ 0 ∨ v ≠ 0) ∧
    ∀ i, pos k i → ¬pos (k+1) i → u + t i * v = 0

theorem wallBound (n : ℕ) (t : I → ℝ) (ht : Function.Injective t)
    (pos : ℕ → I → Prop) (edge : Shared n t pos)
    (first : ∀ i, pos 0 i) (last : ∀ i, ¬pos n i) :
    Fintype.card I ≤ n := by
  classical
  have drop (i : I) : ∃ k : Fin n, pos k.val i ∧ ¬pos (k.val+1) i := by
    by_contra! stays
    have persist : ∀ j, j ≤ n → pos j i := by
      intro j hj
      induction j with
      | zero => exact first i
      | succ j ih =>
        exact stays ⟨j, hj⟩ (ih (Nat.le_of_succ_le hj))
    exact last i (persist n le_rfl)
  choose k hk using drop
  have inj : Function.Injective k := by
    intro i j h
    obtain ⟨u, v, nz, vanish⟩ := edge (k j).val (k j).isLt
    have hi := hk i
    rw [h] at hi
    have ci := vanish i hi.1 hi.2
    have cj := vanish j (hk j).1 (hk j).2
    have hv : v ≠ 0 := by
      intro he
      rw [he, mul_zero, add_zero] at ci
      exact nz.elim (fun z => z ci) (fun z => z he)
    exact ht (mul_right_cancel₀ hv (by linarith : t i * v = t j * v))
  simpa using Fintype.card_le_of_injective k inj

-- Compare A with a second normalized loss B, choosing B or -B so
-- the signed reading is nonpositive at the last exposing functional.
theorem shortPath (n : ℕ) (t : I → ℝ) (ht : Function.Injective t)
    (lo : ∀ i, 0 ≤ t i) (hi : ∀ i, t i ≤ 1)
    (short : n < Fintype.card I)
    (a b : ℕ → ℝ) (x y z : ℝ) (hy : 0 ≤ y) (sign : -y ≤ z)
    (win : ∀ i, 0 < x + t i * z → 0 < a 0 + t i * b 0)
    (bad : a n < 0) (orient : b n ≤ 0)
    (edge : Shared n t (fun k i => 0 < a k + t i * b k)) :
    x ≤ y := by
  by_contra! h
  apply (Nat.not_le_of_lt short)
  apply wallBound n t ht _ edge
  · intro i
    apply win
    have h₁ := mul_le_mul_of_nonneg_left sign (lo i)
    have h₂ := mul_le_mul_of_nonneg_right (hi i) hy
    linarith
  · intro i
    exact not_lt.mpr (add_nonpos bad.le (mul_nonpos_of_nonneg_of_nonpos (lo i) orient))

-- On a negative cone +a/gamma is an allowed shift. Thus M ≤ gamma*T.
-- G is the rescaled common minimum, T is the undilated deficit.
theorem price (M G T γ L ε : ℝ) (hG : 0 ≤ G) (hGM : G ≤ M)
    (hT : 0 ≤ T) (hL : 0 ≤ L) (he : 0 ≤ ε)
    (shift : M ≤ γ*T) (scale : γ ≤ ε*L) :
    0 ≤ L*T+G ∧ (1-ε)*(L*T+M) ≤ L*T+G ∧ L*T+G ≤ L*T+M ∧
    (M ≤ G → L*T+G = L*T+M) := by
  refine ⟨add_nonneg (mul_nonneg hL hT) hG, ?_, add_le_add_left hGM _, ?_⟩
  · have h := shift.trans (mul_le_mul_of_nonneg_right scale hT)
    linarith [mul_nonneg he (hG.trans hGM)]
  · intro h
    rw [le_antisymm h hGM]

#print axioms wallBound
#print axioms shortPath
#print axioms price
end Visible
