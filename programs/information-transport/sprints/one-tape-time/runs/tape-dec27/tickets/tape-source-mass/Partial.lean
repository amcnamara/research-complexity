import Trim

/-!
Localize Adaptive.productBound (Khanukov, v1.0.1) to a subcube.
Keep all other colors at the reference word and remove the YES catalogue once.
-/
namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section
variable {N T H k B : ℕ} {Z S Q : Type}

def zone (x : Word N) (J : Finset (Fin N)) :=
  univ.filter fun y : Word N => ∀ i, i ∉ J → y i = x i

def rich (x : Word N) (A Y : Finset (Word N)) (C : ℕ) (J : Finset (Fin N)) :=
  2^J.card ≤ ((zone x J ∩ A) \ Y).card * 2^(C+1)

theorem removeYes {F Y : Finset (Word N)} {a C c : ℕ}
    (many : 2^a ≤ F.card * 2^c) (price : c ≤ C)
    (room : H+1+c ≤ a) (cat : Y.card ≤ 2^H) :
    2^a ≤ (F \ Y).card * 2^(C+1) := by
  have big : 2^(H+1) ≤ F.card := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^c by positivity)
    rw [← pow_add]
    exact (Nat.pow_le_pow_right (by decide) room).trans many
  rw [pow_succ] at big
  have cut : (F ∩ Y).card ≤ Y.card := card_le_card inter_subset_right
  have split := card_sdiff_add_card_inter F Y
  apply many.trans
  calc
    _ ≤ ((F \ Y).card * 2) * 2^C :=
      Nat.mul_le_mul (by omega) (Nat.pow_le_pow_right (by decide) price)
    _ = _ := by rw [pow_succ]; ring

variable [Fintype Z] [Fintype S] {X : S → Word N} {a : S → Adaptive.Path Q}
    {c : S → Paint Z} {M : Machine Q} {A Y : Finset (Word N)}
    {f : Z → S → ℕ × ℕ}

theorem partialProduct (r : ∀ s, Full M (X s) T (a s))
    (ok : ∀ y b, Full M y T b → y ∈ A)
    (matchCode : ∀ z s u, f z u = f z s →
      Match T z (c s) (c u) (X s) (X u) (a s) (a u))
    (s : S) (u : Finset Z) (p : Z → ℕ)
    (good : ∀ z, 2^(part T N (c s) (a s) z).card ≤
      (blocks X (f z) s (part T N (c s) (a s) z)).card * 2^(p z)) :
    let J := part T N (c s) (a s)
    2^(∑ z ∈ u, (J z).card) ≤ (zone (X s) (u.biUnion J) ∩ A).card * 2^(∑ z ∈ u, p z) := by
  intro J
  let V z := blocks X (f z) s (J z)
  let D z := if z ∈ u then V z else {mask (J z) (X s)}
  have cover : ∀ i, ∃! z, i ∈ J z := fullPartition (r s) c
  have wit (z : Z) (v : Word N) (hv : v ∈ D z) :
      ∃ t, f z t = f z s ∧ mask (J z) (X t) = v := by
    by_cases h : z ∈ u
    · rw [show D z = V z from if_pos h] at hv
      obtain ⟨t,ht,e⟩ := mem_image.mp hv
      exact ⟨t,(mem_filter.mp ht).2,e⟩
    · rw [show D z = {mask (J z) (X s)} from if_neg h] at hv
      exact ⟨s,rfl,(mem_singleton.mp hv).symm⟩
  have vol : (∏ z, (D z).card) ≤ (zone (X s) (u.biUnion J) ∩ A).card := by
    apply productBound cover
    · intro y hy
      refine mem_inter.mpr ⟨mem_filter.mpr ⟨mem_univ _,?_⟩,?_⟩
      · intro i hi
        obtain ⟨z,hz⟩ := (cover i).exists
        have out : z ∉ u := fun h => hi (mem_biUnion.mpr ⟨z,h,hz⟩)
        have hz' := hy z
        rw [show D z = {mask (J z) (X s)} from if_neg out] at hz'
        simpa [mask,hz] using congrFun (mem_singleton.mp hz') i
      · choose t ht eq using fun z => wit z _ (hy z)
        apply ok
        apply splice (fun z => r (t z)) (fun z => matchCode z s _ (ht z)) (r s)
        intro z i hi
        change i ∈ J z at hi
        simpa [mask,hi] using congrFun (eq z).symm i
    · intro z v hv
      obtain ⟨_,_,rfl⟩ := wit z v hv
      funext i
      simp [mask]
  have eq : (∏ z, (D z).card) = ∏ z ∈ u, (V z).card := by
    simp only [D,apply_ite Finset.card,card_singleton,prod_ite_mem,univ_inter]
  rw [eq] at vol
  have all : (∏ z ∈ u, 2^(J z).card) ≤ ∏ z ∈ u, ((V z).card * 2^(p z)) :=
    nat_prod_mono u good
  rw [prod_pow_eq_pow_sum,prod_mul_distrib,prod_pow_eq_pow_sum] at all
  exact all.trans (Nat.mul_le_mul_right _ vol)

theorem selectMask (r : ∀ s, Full M (X s) T (a s))
    (ok : ∀ y b, Full M y T b → y ∈ A)
    (matchCode : ∀ z s u, f z u = f z s →
      Match T z (c s) (c u) (X s) (X u) (a s) (a u))
    (s : S) (p : Z → ℕ) (cat : Y.card ≤ 2^H) (budget : ∑ z, p z ≤ B)
    (fit : B + H < N)
    (narrow : ∀ z, (part T N (c s) (a s) z).card ≤ k)
    (good : ∀ z, 2^(part T N (c s) (a s) z).card ≤
      (blocks X (f z) s (part T N (c s) (a s) z)).card * 2^(p z)) :
    ∃ u : Finset Z, ∑ z ∈ u, p z ≤ allowance N B H k ∧
      rich (X s) A Y (allowance N B H k) (u.biUnion (part T N (c s) (a s))) := by
  let J := part T N (c s) (a s)
  have cover : ∀ i, ∃! z, i ∈ J z := fullPartition (r s) c
  have eq := partitionSum J cover
  have rate : N * ∑ z, p z ≤ B * ∑ z, (J z).card := by
    rw [eq,Nat.mul_comm B N]
    exact Nat.mul_le_mul_left _ budget
  obtain ⟨u,_,room,price⟩ := trim (H := H) (fun z => (J z).card) p univ
    (by change H+1+∑ z, p z ≤ ∑ z, (J z).card; omega) rate narrow (by omega)
  have sep : (↑u : Set Z).PairwiseDisjoint J := by
    intro z _ v _ ne
    exact disjoint_left.mpr fun i hi hv => ne ((cover i).unique hi hv)
  refine ⟨u,price,?_⟩
  unfold rich
  rw [card_biUnion sep]
  exact removeYes (partialProduct r ok matchCode s u p good) price room cat

end
end Transport

#print axioms Transport.partialProduct
#print axioms Transport.selectMask
