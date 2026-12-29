import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Ring

/-! Pointwise over a fixed input, lists here consist of accepted signs only.
The hypotheses on lengths concern their support before any cancellation. -/
namespace BoundedTags

def bit (b : Bool) : ℤ := if b then 1 else 0
def sign (pos : Bool) : ℤ := if pos then 1 else -1

structure Tests (p q e : Bool) (m : ℕ) where
  own : List ℤ
  prior : List ℤ
  both : List ℤ
  meet : List ℤ
  join : List ℤ
  sums : own.sum = bit p ∧ prior.sum = bit (p && e) ∧ both.sum = bit (p && q) ∧
    meet.sum = bit ((p && e) && (p && q)) ∧ join.sum = bit ((p && e) || (p && q))
  bounds : own.length ≤ m ∧ prior.length ≤ m ∧ both.length ≤ m ∧ meet.length ≤ m ∧
    join.length ≤ m

variable {p q e : Bool} {m : ℕ}

def tags (pos : Bool) (t : Tests p q e m) : List ℤ :=
  sign pos :: (if pos then t.prior.map Neg.neg ++ t.meet
               else t.own ++ t.own ++ t.both.map Neg.neg ++ t.join.map Neg.neg)

theorem retain (pos : Bool) (t : Tests p q e m) :
    (tags pos t).head? = some (sign pos) := rfl

theorem support (pos : Bool) (t : Tests p q e m) :
    (tags pos t).length ≤ 1 + (if pos then 2 else 4) * m := by
  obtain ⟨_, _, _, _, _⟩ := t.bounds
  cases pos <;> simp [tags] <;> omega

theorem neg_sum (l : List ℤ) : (l.map Neg.neg).sum = -l.sum := by
  induction l with
  | nil => simp
  | cons a l ih => simp only [List.map_cons, List.sum_cons, ih]; ring

theorem weight (pos : Bool) (t : Tests p q e m) :
    (tags pos t).sum = if p && !q then 1 - bit e else sign pos := by
  obtain ⟨h₁, h₂, h₃, h₄, h₅⟩ := t.sums
  cases pos <;> simp only [tags, Bool.false_eq_true, if_false, if_true, List.sum_cons,
    List.sum_append, neg_sum, h₁, h₂, h₃, h₄, h₅] <;>
    cases p <;> cases q <;> cases e <;> decide

open Classical

theorem singleton {W : Type} [LinearOrder W] (words : Finset W) (hn : words.Nonempty)
    (pos early : W → Bool) (t : ∀ w, Tests true false (early w) m)
    (he : ∀ w ∈ words, early w = true ↔ ∃ u ∈ words, u < w) :
    (∑ w ∈ words, (tags (pos w) (t w)).sum) = 1 := by
  let a := words.min' hn
  have ha : a ∈ words := words.min'_mem hn
  have least : ∀ w ∈ words, a ≤ w := fun w hw => words.min'_le w hw
  rw [Finset.sum_eq_single_of_mem a ha]
  · have no : ¬ ∃ u ∈ words, u < a := by
      rintro ⟨u, hu, hlt⟩
      exact not_lt_of_ge (least u hu) hlt
    simp [weight, bit, he a ha, no]
  · intro w hw ne
    have prior : ∃ u ∈ words, u < w := ⟨a, ha, lt_of_le_of_ne (least w hw) (Ne.symm ne)⟩
    simp [weight, bit, he w hw, prior]

-- Twice the signed cardinality of the strict, weak and mixed pair lists.
theorem pairs (f g : ℤ) (h : f - g = 0 ∨ f - g = 2) :
    f * (f - 1) + g * (g + 1) - 2 * f * g = f - g := by
  have id : f * (f - 1) + g * (g + 1) - 2 * f * g = (f - g) * (f - g - 1) := by ring
  rw [id]
  rcases h with h | h <;> rw [h] <;> decide

-- Signed monotone Boolean slots along a three-point increasing chain.
structure Slot where
  pos : Bool
  low : Bool
  mid : Bool
  high : Bool
  step₁ : low = true → mid = true
  step₂ : mid = true → high = true

def score (f : Slot → Bool) (l : List Slot) :=
  (l.map (fun a => sign a.pos * bit (f a))).sum

theorem peak (l : List Slot) :
    2 * score Slot.mid l - score Slot.low l - score Slot.high l ≤ (l.length : ℤ) := by
  induction l with
  | nil => simp [score]
  | cons a l ih =>
    have h : 2 * (sign a.pos * bit a.mid) - sign a.pos * bit a.low -
        sign a.pos * bit a.high ≤ 1 := by
      rcases a with ⟨s, x, y, z, hx, hy⟩
      cases x <;> cases y <;> cases z <;> cases s <;> simp_all [sign, bit]
    simp only [score, List.map_cons, List.sum_cons, List.length_cons, Nat.cast_add,
      Nat.cast_one] at ih ⊢
    omega

#print axioms retain
#print axioms support
#print axioms weight
#print axioms singleton
#print axioms pairs
#print axioms peak
end BoundedTags
