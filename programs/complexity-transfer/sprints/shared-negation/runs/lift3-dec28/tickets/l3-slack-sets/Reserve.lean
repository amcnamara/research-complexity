import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Data.Finset.Card

/-! Arithmetic and correctness of the guard in (13)-(14).
The existence of the blocks, the color separation and the correctness of
the tests on the true support are separate premises of the application. -/
namespace SlackReserve

open Finset
open scoped Classical
variable {I : Type*} [Fintype I]

def Live (m n c : I → ℕ) (h : ℕ) : Prop :=
  (∑ i, c i) = h ∧ ∀ i, m i ≤ c i ∧ c i ≤ n i

def wrong (m c : I → ℕ) (T : Finset I) : Prop :=
  ∃ i, i ∉ T ∧ m i < c i

def shift (c δ : I → ℕ) (i : I) : ℕ := c i + δ i

def color (J : ℕ) (wt c : I → ℕ) : ℕ := (∑ i, wt i * c i) % J

theorem recolor (J : ℕ) (wt c δ : I → ℕ) :
    color J wt (shift c δ) = (color J wt c + color J wt δ) % J := by
  simp only [color, shift, Nat.mul_add, sum_add_distrib]
  exact Nat.add_mod _ _ _

theorem reserve {m n c δ : I → ℕ} {h a : ℕ} {T : Finset I}
    (hl : Live m n c h) (mass : (∑ i, δ i) = a)
    (room : ∀ i, c i + δ i + n i / 32 ≤ n i)
    (inside : ∀ i ∈ T, 2 ≤ δ i) (outside : ∀ i ∉ T, δ i = 0)
    (ok : ¬wrong m c T) :
    Live m n (shift c δ) (h + a) ∧
    (∀ i, m i < shift c δ i ↔ i ∈ T) ∧
    (∀ i ∈ T, m i + 2 ≤ shift c δ i) ∧
    (∀ i, shift c δ i + n i / 32 ≤ n i) := by
  refine ⟨⟨?_, ?_⟩, ?_, ?_, room⟩
  · simp only [shift, sum_add_distrib, hl.1, mass]
  · intro i
    have := (hl.2 i).1
    have hr := room i
    unfold shift
    omega
  · intro i
    constructor
    · intro hi
      by_contra hn
      exact ok ⟨i, hn, by simpa [shift, outside i hn] using hi⟩
    · intro hi
      have := (hl.2 i).1
      have hd := inside i hi
      unfold shift
      omega
  · intro i hi
    exact Nat.add_le_add (hl.2 i).1 (inside i hi)

/-- A fine cap needs no more support positions than its slack. -/
theorem support_bound {m n c : I → ℕ} {h : ℕ} (hl : Live m n c h) :
    (univ.filter (fun i ↦ m i < c i)).card + ∑ i, m i ≤ h := by
  have ct : (univ.filter (fun i ↦ m i < c i)).card =
      ∑ i, (if m i < c i then 1 else 0 : ℕ) := by
    rw [← sum_filter]
    simp
  rw [← hl.1, ct, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  have := (hl.2 i).1
  split <;> omega

/-- For each live fine cap at least one candidate passes the guard.
Every surviving candidate is tested only with its true coarse support.
This proves the OR of ANDs for either required sign. -/
theorem decide {m n : I → ℕ} {h a : ℕ}
    (sets : Finset (Finset I)) (δ : Finset I → I → ℕ)
    (test : (I → ℕ) → Finset I → Prop) (wanted : Prop)
    (someLive : ∃ c, Live m n c h)
    (cover : ∀ c, Live m n c h → ∃ T ∈ sets, ¬wrong m c T)
    (mass : ∀ T ∈ sets, (∑ i, δ T i) = a)
    (room : ∀ c, Live m n c h → ∀ T ∈ sets, ∀ i, c i + δ T i + n i / 32 ≤ n i)
    (inside : ∀ T ∈ sets, ∀ i ∈ T, 2 ≤ δ T i)
    (outside : ∀ T ∈ sets, ∀ i ∉ T, δ T i = 0)
    (spec : ∀ c' T, T ∈ sets → Live m n c' (h + a) →
      (∀ i, m i < c' i ↔ i ∈ T) →
      (∀ i ∈ T, m i + 2 ≤ c' i) →
      (∀ i, c' i + n i / 32 ≤ n i) → (test c' T ↔ wanted)) :
    (∃ c, Live m n c h ∧
       ∀ T ∈ sets, wrong m c T ∨ test (shift c (δ T)) T) ↔ wanted := by
  have truth : ∀ c, Live m n c h → ∀ T ∈ sets, ¬wrong m c T →
      (test (shift c (δ T)) T ↔ wanted) := by
    intro c hc T ht ok
    obtain ⟨hl, hs, hi, hr⟩ := reserve hc (mass T ht) (room c hc T ht)
      (inside T ht) (outside T ht) ok
    exact spec _ _ ht hl hs hi hr
  constructor
  · rintro ⟨c, hc, answers⟩
    obtain ⟨T, ht, ok⟩ := cover c hc
    exact (truth c hc T ht ok).mp ((answers T ht).resolve_left ok)
  · intro yes
    obtain ⟨c, hc⟩ := someLive
    refine ⟨c, hc, ?_⟩
    intro T ht
    by_cases bad : wrong m c T
    · exact Or.inl bad
    · exact Or.inr ((truth c hc T ht bad).mpr yes)

#print axioms recolor
#print axioms reserve
#print axioms support_bound
#print axioms decide

end SlackReserve
