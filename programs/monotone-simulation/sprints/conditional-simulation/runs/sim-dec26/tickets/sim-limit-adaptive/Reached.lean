import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace Reached

/-- A positive first comparison orders the two subtrees. Within a
    subtree use the induction hypothesis for the remaining bits. -/
theorem ordered (b c x y k : ℕ) (inc : b ≤ c) (small : x < k)
    (child : b = c → x ≤ y) : b*k+x ≤ c*k+y := by
  rcases inc.eq_or_lt with e | lt
  · subst c
    exact Nat.add_le_add_left (child rfl) _
  · have h := Nat.mul_le_mul_right k (show b+1 ≤ c from lt)
    rw [Nat.add_mul, Nat.one_mul] at h
    omega

/-- A positive output after its transcript is fixed cannot fall
    unless the transcript changes. -/
theorem drop {A T : Type} [Preorder A] (run : A → T) (out : T → A → Prop)
    (positive : ∀ t, ∀ a b : A, a ≤ b → out t a → out t b)
    {a b : A} (le : a ≤ b) (ha : out (run a) a) (hb : ¬ out (run b) b) :
    run a ≠ run b := by
  intro eq
  apply hb
  rw [← eq]
  exact positive _ _ _ le ha

/-- On any slice of B, freely increasing the other positions of T
    gives a positive union of the frozen answers. -/
theorem cover {T R : Type} (gate : T → R → Prop) (rel : T → T → Prop)
    (self : ∀ t, rel t t)
    (closed : ∀ s t x, rel s t → gate s x → gate t x)
    (t : T) (x : R) : (∃ s, rel s t ∧ gate s x) ↔ gate t x := by
  constructor
  · rintro ⟨s,hs,hx⟩
    exact closed s t x hs hx
  · exact fun h => ⟨t,self t,h⟩

/-- A set of ones of a known weight can be identified by containment. -/
theorem slice {E : Type} (a b : Finset E) (le : a ⊆ b) (card : a.card = b.card) :
    a = b := Finset.eq_of_subset_of_card_le le card.ge

/-- The gated answer needs to be correct only at u = j. -/
theorem cut (u y j : ℕ) (bit : y ≤ 1) (test : Prop)
    (exactAt : u = j → (test ↔ y = 1)) :
    u+y ≥ j+1 ↔ u ≥ j+1 ∨ (u ≥ j ∧ test) := by
  by_cases h : u = j
  · rw [exactAt h]
    omega
  · by_cases g : u ≥ j
    · have : u ≥ j+1 := by omega
      simp [this, show u + y ≥ j + 1 by omega]
    · simp [g, show ¬ u ≥ j+1 by omega, show ¬ u + y ≥ j+1 by omega]

/-- Loss of the output on discarded draws has range at most the
    discard mass, since all discarded outputs are replaced by zero. -/
theorem gap (Y N gamma err D M lo hi span : ℝ)
    (original : gamma ≤ Y - N) (budget : M * span + D ≤ gamma/2)
    (slope : 0 ≤ M) (dist : hi-lo ≤ span) (loss : err ≤ D) :
    gamma/2 ≤ (Y - err + M*lo) - (N + M*hi) := by
  linarith [mul_le_mul_of_nonneg_left dist slope]

#print axioms ordered
#print axioms drop
#print axioms cover
#print axioms slice
#print axioms cut
#print axioms gap

end Reached
