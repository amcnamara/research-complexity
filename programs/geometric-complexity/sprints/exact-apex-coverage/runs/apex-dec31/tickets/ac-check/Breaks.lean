import Mathlib.Data.Real.Basic
import Mathlib.Data.Set.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith

/- On a fixed price line, W g m b says gate g has a term m * x + b.
   A change needs distinct active scalar slopes. The intercept may be
   arbitrary and several gates may change at once. -/
namespace ApexReview

def Active (T : ℕ → ℝ → Prop) (x : ℝ) (m : ℕ) : Prop :=
  ∃ b, T m b ∧ ∀ n c, T n c → (n : ℝ) * x + c ≤ (m : ℝ) * x + b

theorem ordered {T : ℕ → ℝ → Prop} {x y : ℝ} {m n : ℕ}
    (h : x < y) (hx : Active T x m) (hy : Active T y n) : m ≤ n := by
  obtain ⟨b, hb, hx⟩ := hx
  obtain ⟨c, hc, hy⟩ := hy
  by_contra! hnm
  have ht : (n : ℝ) < m := Nat.cast_lt.mpr hnm
  have hp := mul_pos (sub_pos.mpr ht) (sub_pos.mpr h)
  linarith only [hx n c hc, hy m b hb, hp]

variable {s B : ℕ}

def breaks (W : Fin s → ℕ → ℝ → Prop) : Set ℝ :=
  {x | ∃ g m n, m < n ∧ Active (W g) x m ∧ Active (W g) x n}

theorem all_heights (W : Fin s → ℕ → ℝ → Prop)
    (bound : ∀ g m b, W g m b → m ≤ B) :
    (breaks W).Finite ∧ Nat.card (breaks W) ≤ s * B := by
  have assign : ∀ x : breaks W, ∃ p : Fin s × Fin B, ∃ n : ℕ,
      p.2.val < n ∧ Active (W p.1) x p.2.val ∧ Active (W p.1) x n := by
    intro x
    obtain ⟨g, m, n, h, hm, hn⟩ := x.property
    have ⟨b, hb, _⟩ := hn
    exact ⟨(g, ⟨m, h.trans_le (bound g n b hb)⟩), n, h, hm, hn⟩
  choose f hf using assign
  have different (x y : breaks W) (hlt : x.val < y.val) : f x ≠ f y := by
    intro eq
    obtain ⟨n, hn, _, hxn⟩ := hf x
    obtain ⟨_, _, hym, _⟩ := hf y
    rw [eq] at hn hxn
    exact not_le_of_gt hn (ordered hlt hxn hym)
  have inj : Function.Injective f := by
    intro x y eq
    rcases lt_trichotomy x.val y.val with h | h | h
    · exact (different x y h eq).elim
    · exact Subtype.ext h
    · exact (different y x h eq.symm).elim
  refine ⟨Set.finite_coe_iff.mp (Finite.of_injective f inj), ?_⟩
  simpa only [Nat.card_eq_fintype_card, Fintype.card_prod, Fintype.card_fin] using
    Nat.card_le_card_of_injective f inj

#print axioms ordered
#print axioms all_heights
end ApexReview
