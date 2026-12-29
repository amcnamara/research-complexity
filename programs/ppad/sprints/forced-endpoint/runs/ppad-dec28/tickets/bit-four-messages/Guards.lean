import Trim
import Mathlib.Data.Finset.Sigma
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Sigma

/- At fixed permutation and marker, Z x consists of the guard sequences
   at the data word x in one projection of a reply class. A later mate
   remains in Z, but may induce a different third message. -/
namespace GuardFibre
open Finset Trim

variable {X Q C : Type} [Fintype X] [Fintype Q] [Fintype C] {h : ℕ}

theorem price (Z : X → Finset (Word h Q)) (third : X → Word h Q → C)
    (bound : ℕ) (small : ∀ (r : Word h Q) (c : C) (T : Finset X),
      (∀ x ∈ T, r ∈ Z x ∧ third x r = c ∧ ∀ j ≤ h, mate (Z x) j r) → T.card ≤ bound) :
    (∑ x, (Z x).card) * Fintype.card Q ≤
      (Fintype.card (Word h Q × C) * bound) * Fintype.card Q +
      Fintype.card X * ((h+1) * (h * Fintype.card (Word h Q))) := by
  classical
  choose A sub loss ready using fun x => all_boundaries (Z x)
  let S := (univ : Finset X).sigma A
  let msg : (Σ _ : X, Word h Q) → Word h Q × C := fun z => (z.2,third z.1 z.2)
  have each (rc : Word h Q × C) : (S.filter fun z => msg z = rc).card ≤ bound := by
    let H := S.filter fun z => msg z = rc
    have spec (z) (hz : z ∈ H) : z.2 ∈ A z.1 ∧ z.2 = rc.1 ∧ third z.1 z.2 = rc.2 := by
      obtain ⟨inS,eq⟩ := mem_filter.mp hz
      exact ⟨(mem_sigma.mp inS).2,congrArg Prod.fst eq,congrArg Prod.snd eq⟩
    have inj : Set.InjOn Sigma.fst (H : Set (Σ _ : X, Word h Q)) := by
      rintro ⟨x,r⟩ hx ⟨y,s⟩ hy e
      change x = y at e
      subst y
      have eq : r = s := (spec _ hx).2.1.trans (spec _ hy).2.1.symm
      rw [eq]
    change H.card ≤ bound
    rw [← card_image_of_injOn inj]
    apply small rc.1 rc.2
    intro x hx
    obtain ⟨z,hz,rfl⟩ := mem_image.mp hx
    obtain ⟨inA,eq,he⟩ := spec _ hz
    rw [← eq]
    exact ⟨sub _ inA,he,ready _ _ inA⟩
  have kept : (∑ x, (A x).card) ≤ Fintype.card (Word h Q × C) * bound := by
    calc
      _ = S.card := (card_sigma _ _).symm
      _ = ∑ rc, (S.filter fun z => msg z = rc).card :=
        card_eq_sum_card_fiberwise fun z _ => mem_univ (msg z)
      _ ≤ ∑ _rc : Word h Q × C, bound := sum_le_sum fun rc _ => each rc
      _ = _ := by simp
  let L := (h+1) * (h * Fintype.card (Word h Q))
  have by_x (x : X) : (Z x).card * Fintype.card Q ≤
      (A x).card * Fintype.card Q + L := by
    have t := loss x
    rw [Nat.sub_mul] at t
    change _ ≤ L at t
    omega
  rw [sum_mul]
  apply (sum_le_sum (fun x _ => by_x x)).trans
  rw [sum_add_distrib, ← sum_mul]
  exact Nat.add_le_add (Nat.mul_le_mul_right _ kept) (by simp [L])

#print axioms price
end GuardFibre
