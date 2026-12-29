import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum

namespace Validity
open Fintype

section Face
variable {X : Type}

structure Word (X : Type) where
  u : Bool
  v : Bool
  x : X

def origin (o : X) : Word X := ⟨false, false, o⟩
def S (R : Word X → Bool) (w : Word X) : Word X := ⟨true, R w, w.x⟩
def P (w : Word X) : Word X := ⟨w.u, false, w.x⟩

def passes (o : X) (R : Word X → Bool) (w : Word X) :=
  P (S R w) ≠ w ∨ (w ≠ origin o ∧ S R (P w) ≠ w)

theorem source (o : X) (R : Word X → Bool) :
    P (origin o) = origin o ∧ S R (origin o) ≠ origin o := by
  simp [origin, S, P]

theorem realizes (o : X) (R : Word X → Bool)
    (face : ∀ w, R w = false → w.u = true ∧ w.v = false) (w : Word X) :
    passes o R w ↔ R w = true := by
  rcases w with ⟨u, v, x⟩
  have h := face ⟨u, v, x⟩
  cases u <;> cases v <;> simp [passes, S, P, origin] at h ⊢ <;> exact h

end Face

/-- The length with the largest usable prefix. b is its header cost, c the
suffix header cost. Larger gate totals cannot pay for their extra gate, and
nonlarger totals necessarily lose a header step if the prefix grows. -/
theorem ceiling {g s g' s' b c b' c' v v' a a' : Nat}
    (same : b + c + (g+s)*v + a = b' + c' + (g'+s')*v' + a')
    (cost : c < v)
    (wide : g+s < g'+s' → v ≤ v' ∧ a ≤ a')
    (small : g'+s' ≤ g+s → v' ≤ v ∧ a' ≤ a)
    (header : g < g' → b ≤ b')
    (flat : g < g' → g'+s' ≤ g+s → b' = b)
    (jump : s' < s → c' < c) : g' ≤ g := by
  by_contra! gt
  by_cases h : g+s < g'+s'
  · obtain ⟨hw, ha⟩ := wide h
    have bound := Nat.mul_le_mul (show g+s+1 ≤ g'+s' from h) hw
    rw [Nat.add_mul, Nat.one_mul] at bound
    have := header gt
    omega
  · have le := Nat.le_of_not_gt h
    obtain ⟨hw, ha⟩ := small le
    have bound := Nat.mul_le_mul le hw
    have e := flat gt le
    have := jump (by omega)
    omega

section Extract
variable {I X W Z : Type} [Fintype I] [Fintype W] [Fintype Z]

/-- I indexes the required copies. W is the full invalid set. In each
copy, one distinct name is already invalid for every z : Z. -/
theorem clean (member : X → Prop) (bad : I → X → Prop)
    (named : ∀ i x, bad i x → W)
    (separate : ∀ i j x y (hx : bad i x) (hy : bad j y),
      named i x hx = named j y hy → (i, x) = (j, y))
    (item : Z → X) (unique : Function.Injective item)
    (inside : ∀ z, member (item z))
    (required : ∀ i x, member x → bad i x)
    (cap : card W < card I * (card Z + 1)) :
    ∃ i, ∀ x, bad i x ↔ member x := by
  classical
  by_contra none
  have more : ∀ i, ∃ x, bad i x ∧ ¬ member x := by
    intro i
    by_contra no
    apply none
    refine ⟨i, fun x => ⟨fun hx => ?_, required i x⟩⟩
    by_contra h
    exact no ⟨x, hx, h⟩
  let extra i := Classical.choose (more i)
  have outside (i : I) : ¬ member (extra i) := (Classical.choose_spec (more i)).2
  let code (i : I) : Option Z → X := fun z => z.elim (extra i) item
  have inj (i : I) : Function.Injective (code i) := by
    intro v w h
    cases v <;> cases w
    · rfl
    · rename_i z
      change extra i = item z at h
      exact False.elim (outside i (h.symm ▸ inside z))
    · rename_i z
      change item z = extra i at h
      exact False.elim (outside i (h ▸ inside z))
    · exact congrArg some (unique h)
  have allBad (i : I) (z : Option Z) : bad i (code i z) := by
    cases z with
    | none => exact (Classical.choose_spec (more i)).1
    | some z => exact required i _ (inside z)
  let f (p : I × Option Z) := named p.1 (code p.1 p.2) (allBad p.1 p.2)
  have fi : Function.Injective f := by
    rintro ⟨i,z⟩ ⟨j,w⟩ e
    have ij : (i, code i z) = (j, code j w) := separate _ _ _ _ _ _ e
    have e₁ := (Prod.mk.inj ij).1
    subst j
    exact congrArg (Prod.mk i) (inj i (Prod.mk.inj ij).2)
  have h := card_le_of_injective f fi
  rw [card_prod, card_option] at h
  exact Nat.not_le_of_gt cap h

end Extract

/-- After fixing the raw inputs F in a trimmed cone, gates A have two
fixed ports and gates B one. Each input in F and each A gate names
one such port that uses it. C are the remaining gates. -/
theorem trim {F A B C : Type} [Fintype F] [Fintype A] [Fintype B] [Fintype C]
    (used : F ⊕ A → (A × Bool) ⊕ B)
    (separate : Function.Injective used)
    {k : Nat} (tight : card A + card B + card C ≤ k + card F) :
    card C ≤ k := by
  have h := card_le_of_injective used separate
  rw [card_sum, card_sum, card_prod, card_bool] at h
  omega

#print axioms source
#print axioms realizes
#print axioms ceiling
#print axioms clean
#print axioms trim

end Validity
