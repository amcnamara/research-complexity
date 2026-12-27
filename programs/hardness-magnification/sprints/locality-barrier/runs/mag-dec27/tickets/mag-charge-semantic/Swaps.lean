import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Card

/-! One or two transported replacements per chosen index. The left copy starts at a.
In the opposite-parity case a disjoint right copy starts at b. For equal parities
right copies can be dummy coordinates with constant values. -/
namespace SemanticCharge

open Finset

variable {T I A M : Type} [Fintype I] [DecidableEq I]

/-- The hypothesis move includes preservation of membership, the total-parity
    update, and preservation of all the other copies under a local replacement.
    An exterior-parity collision would encode every subset of I by a table in Y. -/
theorem no_collision (Y : Finset T) (read : T → I → Bool → A)
    (total : T → Bool) (par : A → Bool) (msg : A → Bool → M)
    (a b : A) (z : Bool) (ne : a ≠ b)
    (small : Y.card < 2 ^ Fintype.card I)
    (seed : ∃ x ∈ Y, total x = xor z (par a) ∧
      ∀ i, read x i false = a ∧ (par a ≠ par b → read x i true = b))
    (move : ∀ x ∈ Y, ∀ i s c, (s = false ∨ par a ≠ par b) →
      xor (total x) (par (read x i s)) = z → msg (read x i s) z = msg c z →
      ∃ y ∈ Y, total y = xor z (par c) ∧ read y i s = c ∧
        read y i (!s) = read x i (!s) ∧ ∀ j, j ≠ i → ∀ t, read y j t = read x j t) :
    msg a z ≠ msg b z := by
  intro eq
  have flip (x : T) (hx : x ∈ Y) (i : I) (tx : total x = xor z (par a))
      (left : read x i false = a) (right : par a ≠ par b → read x i true = b) :
      ∃ y ∈ Y, total y = xor z (par a) ∧ read y i false = b ∧
        ∀ j, j ≠ i → ∀ t, read y j t = read x j t := by
    have cancel (p : Bool) : xor (xor z p) p = z := by cases z <;> cases p <;> rfl
    obtain ⟨u, hu, tu, lu, ru, ku⟩ := move x hx i false b (.inl rfl)
      (by rw [left, tx, cancel]) (by rw [left, eq])
    by_cases same : par a = par b
    · exact ⟨u, hu, by rw [same, tu], lu, ku⟩
    · have rb : read u i true = b := ru.trans (right same)
      obtain ⟨v, hv, tv, _, lv, kv⟩ := move u hu i true a (.inr same)
        (by rw [rb, tu, cancel]) (by rw [rb, eq])
      exact ⟨v, hv, tv, lv.trans lu, fun j h t => (kv j h t).trans (ku j h t)⟩
  have all (U : Finset I) : ∃ x ∈ Y, total x = xor z (par a) ∧
      (∀ i, read x i false = if i ∈ U then b else a) ∧
      (∀ i, i ∉ U → par a ≠ par b → read x i true = b) := by
    induction U using Finset.induction_on with
    | empty =>
      obtain ⟨x, hx, tx, start⟩ := seed
      exact ⟨x, hx, tx, fun i => by simp [(start i).1], fun i _ => (start i).2⟩
    | @insert i U hi ih =>
      obtain ⟨x, hx, tx, left, right⟩ := ih
      obtain ⟨y, hy, ty, change, keep⟩ :=
        flip x hx i tx (by simpa [hi] using left i) (right i hi)
      refine ⟨y, hy, ty, ?_, ?_⟩
      · intro j
        by_cases ji : j = i
        · subst j
          simpa using change
        · simp [keep j ji, left j, ji]
      · intro j hj d
        simp only [mem_insert, not_or] at hj
        exact (keep j hj.1 true).trans (right j hj.2 d)
  choose f mem _ left _ using all
  let enc (U : Finset I) : ↥Y := ⟨f U, mem U⟩
  have inject : Function.Injective enc := by
    intro U V h
    have e : f U = f V := congrArg Subtype.val h
    ext i
    have k := left U i
    rw [e, left V i] at k
    by_cases hu : i ∈ U <;> by_cases hv : i ∈ V <;> simp_all only [hu, hv,
      ↓reduceIte, ne, Ne.symm ne, not_false_eq_true, iff_self, iff_false, iff_true]
  have bound := Fintype.card_le_of_injective enc inject
  exact (Nat.not_le_of_lt small) (by simpa using bound)

#print axioms no_collision
end SemanticCharge
