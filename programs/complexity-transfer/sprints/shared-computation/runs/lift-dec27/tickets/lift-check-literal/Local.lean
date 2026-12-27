import Std

/- Independent checks for a single address vector, with an arbitrary type of
   tables. A cell toggle preserves the domain and has constant difference on
   each fixed affine defect. No injectivity of the selected literals is used. -/
namespace LiteralCheck

variable {Table : Type}

/-- If one bit toggles the source defect, the host defect is controlled
    exactly by its constant derivative in that direction. -/
theorem oneSided (src host : Table → Bool) (toggle : Table → Table)
    (slope : Bool) (valid : ∀ y, host y = true → src y = true)
    (flips : ∀ y, src (toggle y) = !(src y))
    (fixed : ∀ y, host (toggle y) = Bool.xor (host y) slope) :
    ∀ y, host y = (src y && slope) := by
  intro y
  have a := valid y
  have b := valid (toggle y)
  rw [flips, fixed] at b
  cases h : host y <;> cases k : src y <;> cases slope <;>
    simp_all

/-- This also controls a toggle of an arbitrary other cell, used or unused. -/
theorem coefficients (src host : Table → Bool) (toggle : Table → Table)
    (slope : Bool) (valid : ∀ y, host y = true → src y = true)
    (flips : ∀ y, src (toggle y) = !(src y))
    (fixed : ∀ y, host (toggle y) = Bool.xor (host y) slope)
    (y z : Table) :
    Bool.xor (host y) (host z) = (Bool.xor (src y) (src z) && slope) := by
  have eq := oneSided src host toggle slope valid flips fixed
  rw [eq y, eq z]
  cases src y <;> cases src z <;> cases slope <;> rfl

/-- Fixed complements have no effect on the three-cell derivative, including
    two or three occurrences of the same cell. Each argument is a bit. -/
def defect (offset p q r : Bool) := Bool.xor (Bool.xor offset p) (Bool.xor q r)

theorem derivative (offset p q r dp dq dr : Bool) :
    defect offset (Bool.xor p dp) (Bool.xor q dq) (Bool.xor r dr) =
    Bool.xor (defect offset p q r) (defect false dp dq dr) := by
  revert offset p q r dp dq dr
  decide

/-- If both slots are light, the off-address exclusion implies that
    every row must hit one of them. Three constant rows already refute this.
    The source edges may coincide and so may the two offered letters. -/
theorem noDouble {Edge Letter : Type} (e f : Edge) (i j a b c : Letter)
    (ab : a ≠ b) (ac : a ≠ c) (bc : b ≠ c)
    (hit : ∀ x : Edge → Letter, x e = i ∨ x f = j) : False := by
  rcases hit (fun _ => a) with ai|aj <;>
    rcases hit (fun _ => b) with bi|bj <;>
    rcases hit (fun _ => c) with ci|cj <;>
      first
      | exact ab (ai.trans bi.symm)
      | exact ab (aj.trans bj.symm)
      | exact ac (ai.trans ci.symm)
      | exact ac (aj.trans cj.symm)
      | exact bc (bi.trans ci.symm)
      | exact bc (bj.trans cj.symm)

end LiteralCheck

#print axioms LiteralCheck.oneSided
#print axioms LiteralCheck.coefficients
#print axioms LiteralCheck.derivative
#print axioms LiteralCheck.noDouble
