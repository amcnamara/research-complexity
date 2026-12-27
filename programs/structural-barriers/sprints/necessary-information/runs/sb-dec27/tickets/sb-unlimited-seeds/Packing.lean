import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Count visiting words by radius-one balls, allowing bounded overlap.
A position can be changed on one or on both of the address copies. -/
namespace RareTransition
open Finset

section Count
variable {X Y : Type} (s : Finset X) (t : Finset Y) (E : X → Y → Prop)
  [DecidableRel E]

theorem incidence {a b : ℕ}
    (left : ∀ x ∈ s, a ≤ (t.filter (E x)).card)
    (right : ∀ y ∈ t, (s.filter (fun x => E x y)).card ≤ b) :
    s.card * a ≤ t.card * b := by
  calc
    _ = ∑ _x ∈ s, a := by simp
    _ ≤ ∑ x ∈ s, ∑ y ∈ t, if E x y then 1 else 0 := by
      apply sum_le_sum
      intro x hx
      simpa [← sum_filter] using left x hx
    _ = ∑ y ∈ t, ∑ x ∈ s, if E x y then 1 else 0 := sum_comm
    _ ≤ ∑ _y ∈ t, b := by
      apply sum_le_sum
      intro y hy
      simpa [← sum_filter] using right y hy
    _ = _ := by simp
end Count

variable {P : Type} [DecidableEq P] [Fintype P]
abbrev Word (P : Type) := P → Bool

def diff (x y : Word P) := univ.filter fun p => x p ≠ y p

omit [DecidableEq P] in
theorem same_of_diff (x y z : Word P) (h : diff x y = diff x z) : y = z := by
  funext p
  have e : (x p ≠ y p) ↔ (x p ≠ z p) := by
    simpa [diff] using (show p ∈ diff x y ↔ p ∈ diff x z from h ▸ Iff.rfl)
  cases a : x p <;> cases b : y p <;> cases c : z p <;> simp_all

/-- The support of a mixed input with suffix x. -/
def support (x a b : Word P) := diff x a ∪ diff x b

theorem crossed {x y : Word P} (l r : P → Bool)
    (touched : ∀ p, l p = true ∨ r p = true) :
    support x (fun p => if l p then y p else x p)
      (fun p => if r p then y p else x p) = diff x y := by
  ext p
  rcases touched p with h|h
  · cases k : r p <;> simp [support, diff, h, k]
  · cases k : l p <;> simp [support, diff, h, k]

/-- Y contains the visiting restrictions. The mixed output changes with the
requested cell. Nondefective supports up to size two must have constant
mixed output. An injective charge bounds the number of nearby visitors. -/
theorem splice (x : Word P) (Y : Finset (Word P)) (bad : Finset (Finset P))
    (l r : P → Bool) (touched : ∀ p, l p = true ∨ r p = true)
    (out : Word P → Word P → Bool → Bool)
    (flip : ∀ y ∈ Y, ∀ z : Bool,
      out (fun p => if l p then y p else x p)
        (fun p => if r p then y p else x p) z = z)
    (ok : ∀ a b, (support x a b).Nonempty → (support x a b).card ≤ 2 →
      support x a b ∉ bad → out a b true = out a b false) :
    (Y.filter fun y => y ≠ x ∧ (diff x y).card ≤ 2).card ≤ bad.card := by
  refine card_le_card_of_injOn (diff x) ?_ (fun y _ z _ h => same_of_diff x y z h)
  intro y hy
  obtain ⟨mem, ne, close⟩ := mem_filter.mp hy
  let a := fun p => if l p then y p else x p
  let b := fun p => if r p then y p else x p
  have hs : support x a b = diff x y := crossed l r touched
  have hn : (diff x y).Nonempty := by
    by_contra! no
    exact ne (same_of_diff x y x (by simpa [diff] using no))
  by_contra missed
  have contradiction := ok a b (hs ▸ hn) (by rwa [hs]) (by rwa [hs])
  rw [show out a b true = true from flip y mem true,
      show out a b false = false from flip y mem false] at contradiction
  contradiction

def step (x : Word P) : Option P → Word P
  | none => x
  | some p => fun q => if q = p then !x q else x q

omit [Fintype P] in
theorem step_inj (x : Word P) : Function.Injective (step x) := by
  rintro (_|p) (_|q) eq
  · rfl
  · have := congrFun eq q
    simp [step] at this
  · have := congrFun eq p
    simp [step] at this
  · by_cases h : p = q
    · exact congrArg some h
    have := congrFun eq p
    simp [step, h] at this

def ball (x : Word P) := univ.image (step x)

theorem radius {x y : Word P} (h : y ∈ ball x) : (diff x y).card ≤ 1 := by
  obtain ⟨i, _, rfl⟩ := mem_image.mp h
  cases i with
  | none => simp [step, diff]
  | some p =>
    have sub : diff x (step x (some p)) ⊆ {p} := by
      intro q hq
      by_contra hne
      simp [diff, step, show q ≠ p by simpa using hne] at hq
    exact (card_le_card sub).trans_eq (card_singleton _)

/-- The thin set may be selected from a larger visiting family. -/
theorem packing (S : Finset (Word P)) (D : ℕ)
    (thin : ∀ x ∈ S, (S.filter fun y => y ≠ x ∧ (diff x y).card ≤ 2).card < D) :
    S.card * (Fintype.card P + 1) ≤ 2 ^ Fintype.card P * D := by
  classical
  have ct : (univ : Finset (Word P)).card = 2 ^ Fintype.card P := by
    simp [Word, Fintype.card_fun]
  rw [← ct]
  apply incidence S univ (fun x y => y ∈ ball x)
  · intro x _
    rw [show univ.filter (fun y => y ∈ ball x) = ball x by ext; simp, ball, card_image_of_injective _
      (step_inj x)]
    simp
  intro y _
  let A := S.filter fun x => y ∈ ball x
  change A.card ≤ D
  by_cases h : A.Nonempty
  · obtain ⟨x, hx⟩ := h
    have sub : A.erase x ⊆ S.filter fun z => z ≠ x ∧ (diff x z).card ≤ 2 := by
      intro z hz
      obtain ⟨hne, hz⟩ := mem_erase.mp hz
      have triangle : diff x z ⊆ diff x y ∪ diff z y := by
        intro p hp
        simp [diff] at hp ⊢
        by_cases hxy : x p = y p
        · right
          exact fun he => hp (hxy.trans he.symm)
        exact Or.inl hxy
      refine mem_filter.mpr ⟨(mem_filter.mp hz).1, hne, ?_⟩
      exact (card_le_card triangle).trans ((card_union_le _ _).trans
        (Nat.add_le_add (radius (mem_filter.mp hx).2) (radius (mem_filter.mp hz).2)))
    exact (card_erase_add_one hx).symm.trans_le
      (Nat.succ_le_of_lt ((card_le_card sub).trans_lt (thin x (mem_filter.mp hx).1)))
  · simp [not_nonempty_iff_eq_empty.mp h]

#print axioms splice
#print axioms packing
end RareTransition
