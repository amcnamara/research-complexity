import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Logic.Relation

/-! The saturation step for octagonal descent and the resulting order gaps. -/
namespace Octagons

open Relation

variable {P V : Type} {link : P → P → Prop} {adj : V → V → Prop}

/-- Every port has two distinct mates. No centre has three distinct horizontal
    neighbours. If distinct children respect both links, they fill one row. -/
theorem fills (first : P) (child : P → V) (one : Function.Injective child)
    (walk : ∀ p, ReflTransGen link first p)
    (two : ∀ p, ∃ q r, link p q ∧ link p r ∧ q ≠ r)
    (cap : ∀ x y z w, adj x y → adj x z → y ≠ z → adj x w → w = y ∨ w = z)
    (keep : ∀ p q, link p q → adj (child p) (child q)) :
    ∀ v, ReflTransGen adj (child first) v ↔ ∃ p, child p = v := by
  intro v
  constructor
  · intro h
    induction h with
    | refl => exact ⟨first, rfl⟩
    | @tail u v _ edge ih =>
      obtain ⟨p, rfl⟩ := ih
      obtain ⟨q, r, hq, hr, ne⟩ := two p
      rcases cap _ _ _ _ (keep p q hq) (keep p r hr) (one.ne ne) edge with h | h
      · exact ⟨q, h.symm⟩
      · exact ⟨r, h.symm⟩
  · rintro ⟨p, rfl⟩
    exact ReflTransGen.lift child keep (walk p)

/-- A row indexed by A owns two ports per site. Count the entire next
    component, even if its graph was given as part of a larger universe. -/
theorem doubles {A : Type} [Fintype A] (first : A × Bool) (child : A × Bool → V)
    (one : Function.Injective child)
    (rel : ∀ v, ReflTransGen adj (child first) v ↔ ∃ p, child p = v)
    [Fintype {v // ReflTransGen adj (child first) v}] :
    Fintype.card {v // ReflTransGen adj (child first) v} = 2 * Fintype.card A := by
  let f : A × Bool → {v // ReflTransGen adj (child first) v} :=
    fun p ↦ ⟨child p, (rel _).mpr ⟨p, rfl⟩⟩
  have bij : Function.Bijective f := by
    constructor
    · intro p q h
      exact one (congrArg Subtype.val h)
    · intro v
      obtain ⟨p, hp⟩ := (rel _).mp v.property
      exact ⟨p, Subtype.ext hp⟩
  rw [← Fintype.card_congr (Equiv.ofBijective f bij), Fintype.card_prod,
      Fintype.card_bool, Nat.mul_comm]

def body : ℕ → ℕ
  | 0 => 12
  | i + 1 => body i + (4 + (i + 1) % 3) * (3 * 2 ^ (i + 1))

def order (s : ℕ) : ℕ := 9 + body s + 18 * 2 ^ s

theorem jump (s : ℕ) : order s + 42 * 2 ^ s ≤ order (s + 1) := by
  unfold order
  rw [body.eq_2, Nat.pow_succ]
  have h := Nat.mul_le_mul_right (3 * (2 ^ s * 2)) (Nat.le_add_right 4 ((s+1) % 3))
  omega

#print axioms fills
#print axioms doubles
#print axioms jump
end Octagons
