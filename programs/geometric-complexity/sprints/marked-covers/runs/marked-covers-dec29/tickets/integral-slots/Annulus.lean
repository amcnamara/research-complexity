import Std

/- Integral presentation on the nontrivial two-sheet orbit of T(2, 2j+1).
   Old coordinates are the v₀, u₁, v₁ edges after killing u₀.
   New coordinates use v₀, u₁ and u₁-v₀-v₁ as basis, in that order. -/
namespace IntegralSlots

structure Vec where
  a : Int
  b : Int
  c : Int

def change (v : Vec) : Vec := ⟨v.a - v.c, v.b + v.c, -v.c⟩
def back (v : Vec) : Vec := ⟨v.a - v.c, v.b + v.c, -v.c⟩

theorem invertible (v : Vec) : back (change v) = v ∧ change (back v) = v := by
  cases v
  simp [change, back] <;> omega

-- x times the first lifted relator plus y times the second.
def rel (j x y : Int) : Vec :=
  ⟨-(j+1)*x + j*y, -j*x + (j+1)*y, j*x - (j+1)*y⟩

theorem reduce (j x y : Int) :
    change (rel j x y) = ⟨(2*j+1)*(y-x), 0, j*(y-x)+y⟩ := by
  simp only [change, rel, Int.neg_mul, Int.add_mul, Int.mul_sub, Int.mul_one,
    Int.one_mul, Int.mul_assoc, Vec.mk.injEq]
  omega

theorem diagonal (j : Int) (v : Vec) :
    (∃ x y, v = rel j x y) ↔
      (2*j+1) ∣ (change v).a ∧ (change v).b = 0 := by
  constructor
  · rintro ⟨x, y, rfl⟩
    rw [reduce]
    exact ⟨⟨y-x, rfl⟩, rfl⟩
  · rintro ⟨⟨q, h⟩, hb⟩
    let y := (change v).c - j*q
    refine ⟨y-q, y, ?_⟩
    have eq : change v = change (rel j (y-q) y) := by
      rw [reduce, show y-(y-q) = q by omega, ← h, ← hb,
          show j*q + y = (change v).c by unfold y; omega]
    exact (invertible v).1.symm.trans
      ((congrArg back eq).trans (invertible _).1)

theorem meridian : change ⟨0, 1, 0⟩ = ⟨0, 1, 0⟩ := by rfl

#print axioms invertible
#print axioms reduce
#print axioms diagonal
#print axioms meridian
end IntegralSlots
