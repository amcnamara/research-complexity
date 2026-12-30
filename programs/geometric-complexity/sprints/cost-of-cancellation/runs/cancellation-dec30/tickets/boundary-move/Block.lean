import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Data.Fintype.Card

/-!
The geometric and group-theoretic sources of the sign, and the order
of the pushed lens class, are inputs. No finiteness of the filling group
is used in constructing the injection.
-/
namespace BoundaryBlock

theorem periods (q : ℕ) (hq : 60 ∣ q) :
    ((9 ∣ q ∧ 16 ∣ q) ↔ 720 ∣ q) ∧
    ((720 ∣ q ∧ 25 ∣ q) ↔ 3600 ∣ q) := by omega

/-- The two conditions on the joint image in third homology. -/
theorem zeroImage {A : Type*} [AddCommGroup A] (x : A)
    (h5 : (5 : ℕ) • x = 0) (h37 : (37^2 : ℕ) • x = x) : x = 0 := by
  have h : (1368 : ℕ) • x = 0 := by
    apply add_right_cancel (b := x)
    rw [zero_add, ← succ_nsmul]
    exact h37
  have e : ((5 * 547 + 1 : ℕ) • x) = (1368 * 2 : ℕ) • x := by rfl
  simpa only [add_nsmul, mul_nsmul, h5, h, one_nsmul, nsmul_zero, zero_add] using e

variable {P G : Type*} [Group P] [Group G]

/-- A sign character trivial on the boundary and nontrivial somewhere. -/
structure SignWitness (P : Type*) [Group P] (edge : P) where
  bit : P → Bool
  identity : bit 1 = false
  product : ∀ x y, bit (x * y) = xor (bit x) (bit y)
  boundary : bit edge = false
  odd : ∃ x, bit x = true

variable {edge : P}

def lift (s : SignWitness P edge) (t : {g : G // g * g = 1}) :
    {f : P →* G // f edge = 1} :=
  ⟨{ toFun := fun x => if s.bit x then t.val else 1
     map_one' := by simp [s.identity]
     map_mul' := by
       intro a b
       rw [s.product]
       cases s.bit a <;> cases s.bit b <;> simp [t.property] },
    by change (if s.bit edge then t.val else 1) = 1; simp [s.boundary]⟩

theorem distinct (s : SignWitness P edge) :
    Function.Injective (lift (G := G) s) := by
  obtain ⟨x, hx⟩ := s.odd
  intro t u he
  apply Subtype.ext
  have e := congrArg (fun f : {f : P →* G // f edge = 1} => f.val x) he
  change (if s.bit x then t.val else 1) = (if s.bit x then u.val else 1) at e
  simpa only [hx, if_true] using e

theorem lower (s : SignWitness P edge) [Fintype {g : G // g * g = 1}]
    [Fintype {f : P →* G // f edge = 1}] :
    Fintype.card {g : G // g * g = 1} ≤ Fintype.card {f : P →* G // f edge = 1} :=
  Fintype.card_le_of_injective _ (distinct s)

#print axioms periods
#print axioms zeroImage
#print axioms distinct
#print axioms lower

end BoundaryBlock
