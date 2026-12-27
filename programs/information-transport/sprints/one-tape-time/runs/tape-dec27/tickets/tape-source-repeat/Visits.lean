import Common

/-!
Specialize the common product to actual donor polynomials.
The two extension point vectors are the incident schedules.
The two base points retain possible paused front symbols.
-/
namespace RepeatDonor
open Finset Polynomial
open scoped Classical
noncomputable section

variable {F E W : Type} [Field F] [Field E] {K h s N : ℕ}

def donor (p : Fin K → F) : F[X] := ((degreeLTEquiv F K).symm p).val

def visits (e : F →+* E) (l r : Fin h → E) (a b : F) :
    (Fin K → F) →+ Record F E h where
  toFun p := (fun j => (donor p).eval₂ e (l j),fun j => (donor p).eval₂ e (r j),
    (donor p).eval a, (donor p).eval b)
  map_zero' := by ext <;> simp [donor,Record]
  map_add' := by
    intro p q
    ext <;> simp [donor,Record,eval₂_add,eval_add]

variable [Fintype F] [Fintype E]

theorem decode (S : Fin s → Finset F) (big : ∀ i, K ≤ (S i).card)
    (word : (Fin s → Fin K → F) → W)
    (read : ∀ u v, word u = word v → ∀ i, ∀ a ∈ S i, (donor (u i)).eval a = (donor (v i)).eval a) :
    Function.Injective word := by
  intro u v eq
  have low (p : Fin K → F) : (donor p).degree < K :=
    mem_degreeLT.mp ((degreeLTEquiv F K).symm p).property
  funext i
  apply (degreeLTEquiv F K).symm.injective
  apply Subtype.ext
  change donor (u i) = donor (v i)
  by_contra ne
  have sub : S i ⊆ hit (donor (u i)) (donor (v i)) :=
    fun a ha => mem_filter.mpr ⟨mem_univ _,read u v eq i a ha⟩
  exact (not_le_of_gt (few (low _) (low _) ne)) ((big i).trans (card_le_card sub))

theorem donorBox (base : Fintype.card F = N) (ext : Fintype.card E = N^2)
    (e : F →+* E) (l r : Fin s → Fin h → E) (a b : Fin s → F)
    (p : Fin K → F) (S : Fin s → Finset F) (big : ∀ i, K ≤ (S i).card)
    (word : (Fin s → Fin K → F) → W)
    (read : ∀ u v, word u = word v → ∀ i, ∀ z ∈ S i, (donor (u i)).eval z = (donor (v i)).eval z)
    (acc : Finset W)
    (go : ∀ v, (∀ i, visits e (l i) (r i) (a i) (b i) (v i) =
      visits e (l i) (r i) (a i) (b i) p) → word v ∈ acc)
    (pos : 0 < N) (fit : 4*h+2 ≤ K) :
    N^((K-(4*h+2))*s) ≤ acc.card :=
  box base ext p (fun i => visits e (l i) (r i) (a i) (b i)) word
    (decode S big word read) acc go pos fit

end
end RepeatDonor

#print axioms RepeatDonor.visits
#print axioms RepeatDonor.decode
#print axioms RepeatDonor.donorBox
