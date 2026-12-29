import Std

/- Affine structure expressed using preservation of threefold XOR. -/
namespace AffinePartition
variable {I : Type}
abbrev Bits (I : Type) := I → Bool

def origin : Bits I := fun _ => false
def tri (a b c : Bits I) : Bits I := fun i => a i ^^ b i ^^ c i
def Aff (g : Bits I → Bits I) := ∀ a b c, g (tri a b c) = tri (g a) (g b) (g c)

theorem unary (g : Bits I → Bits I)
    (h : ∀ i, ∃ j, ∃ f : Bool → Bool, ∀ a, g a i = f (a j)) : Aff g := by
  intro a b c
  funext i
  obtain ⟨j, f, hf⟩ := h i
  have table (x y z : Bool) : f (x ^^ y ^^ z) = (f x ^^ f y ^^ f z) := by
    cases x <;> cases y <;> cases z <;> simp <;> cases f true <;> cases f false <;> rfl
  simp only [tri, hf, table]

-- The queried vertices u and v both have outgoing edges in this branch.
-- Only the two compositions need to preserve threefold XOR.
theorem extraSource (S P : Bits I → Bits I)
    (outAff : Aff (P ∘ S)) (inAff : Aff (S ∘ P))
    (p0 : P origin = origin) (s0 : S origin ≠ origin)
    (valid : P (S origin) = origin)
    (u v : Bits I) (hu : S origin = u) (hv : S u = v)
    (outU : P v = u) (outV : P (S v) = v) :
    let a := tri origin u v
    a ≠ origin ∧ P (S a) = a ∧ S (P a) ≠ a := by
  have inU : S (P u) = u := by rw [← hu, valid, hu]
  have inV : S (P v) = v := by rw [outU, hv]
  let a := tri origin u v
  have outA : P (S a) = a := by
    change (P ∘ S) (tri origin u v) = _
    rw [outAff]
    simp only [Function.comp_apply, valid, hv, outU, outV, a]
  have cancel : tri a u v = origin := by
    funext i
    simp only [a, tri, origin]
    cases u i <;> cases v i <;> rfl
  have notIn : S (P a) ≠ a := by
    intro h
    apply s0
    have e := inAff a u v
    simp only [Function.comp_apply, h, inU, inV, cancel, p0] at e
    exact e
  refine ⟨?_, outA, notIn⟩
  intro h
  apply s0
  rw [← hu] at outU
  have he : u = v := by
    funext i
    have hi := congrArg (fun z => z i) h
    simp only [a, tri, origin] at hi
    cases h₁ : u i <;> cases h₂ : v i <;> simp [h₁, h₂] at hi ⊢
  rw [← he, ← hu, valid] at outU
  exact outU.symm

#print axioms unary
#print axioms extraSource
end AffinePartition
