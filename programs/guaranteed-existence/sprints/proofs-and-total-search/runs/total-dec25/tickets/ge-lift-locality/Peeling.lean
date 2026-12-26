import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Abel

/-!
For a tested set of arguments X, a unique neighbor in every nonempty
subset lets us split the array into its tested outputs and a free fiber.
Use bit words with XOR as the additive commutative group G.
-/
namespace Peeling
open Finset

variable {X I Z G : Type} [AddCommGroup G]

def UniqueCell (A : X → Finset I) : Prop :=
  ∀ S : Finset X, S.Nonempty →
    ∃ x ∈ S, ∃ i ∈ A x, ∀ y ∈ S, y ≠ x → i ∉ A y

/-- One digit step: concatenate the digit to the cell address. -/
theorem appendDigit [DecidableEq I] [DecidableEq Z] (A : X → Finset I)
    (good : UniqueCell A) :
    UniqueCell (fun z : X × Z => (A z.1).image (fun i => (i, z.2))) := by
  classical
  intro S hS
  obtain ⟨⟨x,z⟩, hx⟩ := hS
  let P := S.filter fun t => t.2 = z
  have hp : x ∈ P.image Prod.fst := mem_image.mpr ⟨(x,z), mem_filter.mpr ⟨hx,rfl⟩,rfl⟩
  obtain ⟨y,hy,i,hi,only⟩ := good (P.image Prod.fst) ⟨x,hp⟩
  have hmem : (y,z) ∈ S := by
    obtain ⟨⟨u,v⟩,hu,rfl⟩ := mem_image.mp hy
    obtain ⟨h,he⟩ := mem_filter.mp hu
    change v = z at he
    subst v
    exact h
  refine ⟨(y,z), hmem, (i,z), mem_image.mpr ⟨i,hi,rfl⟩, ?_⟩
  rintro ⟨v,w⟩ hv hne h
  obtain ⟨j,hj,he⟩ := mem_image.mp h
  change (j,w) = (i,z) at he
  obtain ⟨rfl,rfl⟩ := Prod.mk.inj he
  exact only v (mem_image.mpr ⟨(v,w),mem_filter.mpr ⟨hv,rfl⟩,rfl⟩)
    (fun e => hne (congrArg (fun t => (t,w)) e)) hj

def read (A : X → Finset I) (u : I → G) (x : X) : G := ∑ i ∈ A x, u i

theorem realize (A : X → Finset I) (good : UniqueCell A) (v : X → G)
    (S : Finset X) : ∃ u : I → G, ∀ x ∈ S, read A u x = v x := by
  classical
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    rcases S.eq_empty_or_nonempty with he|hne
    · subst S
      exact ⟨0, by simp⟩
    obtain ⟨x,hx,i,hi,only⟩ := good S hne
    obtain ⟨u,hu⟩ := ih (S.erase x) (erase_ssubset hx)
    let delta := v x - read A u x
    refine ⟨(fun j => u j + if i = j then delta else 0), ?_⟩
    intro y hy
    unfold read
    rw [sum_add_distrib]
    by_cases he : y = x
    · subst y
      have hdelta : (∑ j ∈ A x, if i = j then delta else 0) = delta := by
        rw [sum_eq_single_of_mem i hi (fun j _ hji => if_neg (Ne.symm hji)), if_pos rfl]
      rw [hdelta]
      change read A u x + (v x - read A u x) = v x
      abel
    · have hz : (∑ j ∈ A y, if i = j then delta else 0) = 0 :=
        sum_eq_zero fun j hj => if_neg (fun e : i = j => only y hy he (e.symm ▸ hj))
      rw [hz,add_zero]
      exact hu y (mem_erase.mpr ⟨he,hy⟩)

theorem onto [Fintype X] (A : X → Finset I) (good : UniqueCell A) :
    Function.Surjective (read A (G := G)) := by
  intro v
  obtain ⟨u,hu⟩ := realize A good v univ
  exact ⟨u, funext fun x => hu x (mem_univ _)⟩

/-- Every tested output tuple has a fiber parametrized by the same type.
    The choice of a section does not have to be computable by a player. -/
theorem split [Fintype X] (A : X → Finset I) (good : UniqueCell A) :
    ∃ e : (I → G) ≃ {u : I → G // read A u = 0} × (X → G),
      ∀ u, (e u).2 = read A u := by
  choose s hs using (onto (G := G) A good)
  have sub (u v : I → G) : read A (u - v) = read A u - read A v := by
    funext x
    simp [read, sum_sub_distrib]
  have add (u v : I → G) : read A (u + v) = read A u + read A v := by
    funext x
    simp [read, sum_add_distrib]
  refine ⟨{ toFun := fun u => (⟨u - s (read A u), by rw [sub, hs, sub_self]⟩, read A u)
            invFun := fun z => z.1.val + s z.2
            left_inv := ?_
            right_inv := ?_ }, fun _ => rfl⟩
  · intro u
    exact sub_add_cancel u _
  · rintro ⟨⟨u,hu⟩,v⟩
    have he : read A (u + s v) = v := by rw [add,hu,hs,zero_add]
    apply Prod.ext
    · apply Subtype.ext
      change u + s v - s (read A (u + s v)) = u
      rw [he, add_sub_cancel_right]
    · exact he

#print axioms appendDigit
#print axioms realize
#print axioms onto
#print axioms split

end Peeling
