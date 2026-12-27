import ExactPrices

/-! A menu entry asserts ones on a set determined without using
any of its masked bits. Count tables by an injective erasure. -/

namespace SoundScan
open Finset
open scoped Classical
noncomputable section
variable {I : Type}

structure Assertion (I : Type) where
  mask : Finset I
  cells : (I → Bool) → Finset I
  inside : ∀ x, cells x ⊆ mask
  stable : ∀ x y, (∀ i, i ∉ mask → x i = y i) → cells x = cells y

namespace Assertion
variable [DecidableEq I] [Fintype I] (A : Assertion I)

def bad (a : ℕ) := univ.filter fun x =>
  a ≤ (A.cells x).card ∧ ∀ i ∈ A.cells x, x i = true

def clear (p : Σ _ : I → Bool, Finset I) (i : I) := if i ∈ p.2 then false else p.1 i

theorem count (a : ℕ) : (A.bad a).card * 2^a ≤ Fintype.card (I → Bool) := by
  let pairs := (A.bad a).sigma fun x => (A.cells x).powerset
  have lo : (A.bad a).card * 2^a ≤ pairs.card := by
    unfold pairs
    rw [card_sigma]
    simpa only [sum_const,nsmul_eq_mul,Nat.cast_id] using
      sum_le_sum (s := A.bad a) fun x hx =>
        (show 2^a ≤ (A.cells x).powerset.card by
          rw [card_powerset]
          exact Nat.pow_le_pow_right (by decide) (mem_filter.mp hx).2.1)
  apply lo.trans
  rw [← card_univ]
  refine card_le_card_of_injOn clear (fun _ _ => mem_univ _) ?_
  rintro ⟨x,R⟩ hR ⟨y,S⟩ hS eq
  obtain ⟨hx,hr⟩ := mem_sigma.mp hR
  obtain ⟨hy,hs⟩ := mem_sigma.mp hS
  have rx : R ⊆ A.cells x := mem_powerset.mp hr
  have sy : S ⊆ A.cells y := mem_powerset.mp hs
  have key (i) : (if i ∈ R then false else x i) = (if i ∈ S then false else y i) :=
    congrFun eq i
  have same := A.stable x y fun i hi => by
    have r : i ∉ R := fun h => hi (A.inside _ (rx h))
    have s : i ∉ S := fun h => hi (A.inside _ (sy h))
    simpa only [if_neg r,if_neg s] using key i
  have xy : x = y := by
    funext i
    by_cases h : i ∈ A.cells x
    · exact ((mem_filter.mp hx).2.2 i h).trans ((mem_filter.mp hy).2.2 i (same ▸ h)).symm
    have r : i ∉ R := fun hi => h (rx hi)
    have s : i ∉ S := fun hi => h (same ▸ sy hi)
    simpa only [if_neg r,if_neg s] using key i
  subst y
  have rs : R = S := by
    ext i
    have aux := key i
    by_cases h : i ∈ A.cells x
    · rw [show x i = true from (mem_filter.mp hx).2.2 _ h] at aux
      by_cases r : i ∈ R <;> by_cases s : i ∈ S <;> simp [r,s] at aux ⊢
    exact iff_of_false (fun hi => h (rx hi)) (fun hi => h (sy hi))
  rw [rs]

def failures (M : Finset (Assertion I)) (a : ℕ) := M.biUnion fun e => e.bad a

theorem many (M : Finset (Assertion I)) (a : ℕ) :
    (failures M a).card * 2^a ≤ M.card * Fintype.card (I → Bool) := by
  apply le_trans (Nat.mul_le_mul_right _ (card_biUnion_le (s := M) (t := fun e => e.bad a)))
  rw [sum_mul]
  simpa only [sum_const,nsmul_eq_mul,Nat.cast_id] using sum_le_sum (s := M) fun e _ => e.count a

theorem safe {M : Finset (Assertion I)} {a : ℕ} {x : I → Bool}
    (ok : x ∉ failures M a) (mem : A ∈ M) (ones : ∀ i ∈ A.cells x, x i = true) :
    (A.cells x).card < a :=
  lt_of_not_ge fun le => ok (mem_biUnion.mpr ⟨A,mem,mem_filter.mpr ⟨mem_univ _,le,ones⟩⟩)


#print axioms many
end Assertion
end
end SoundScan
