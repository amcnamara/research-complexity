import Shared

namespace Threshold.Tree
open Finset
open scoped Classical
noncomputable section

lemma cost_children (S : Finset Tree) (h s l d t : ℕ) (kids : ℕ → Tree)
    (sub : pool h ⊆ S) :
    (branch h s l d t kids).cost S ≤
    6*(2^d-1) + 2*t + 2*((2^d-1)*2^t) + ∑ j ∈ range (2^d), (kids j).cost S := by
  let U := (range (2^d)).biUnion fun j => (kids j).nodes \ S
  have paidKids (j) (hj : j < 2^d) : (kids j).nodes ⊆ U ∪ S := by
    intro z hz
    by_cases a : z ∈ S
    · exact mem_union_right _ a
    exact mem_union_left _ (mem_biUnion.mpr ⟨j,mem_range.mpr hj,mem_sdiff.mpr ⟨hz,a⟩⟩)
  refine (extra _ _ U).trans (Nat.add_le_add
    (cost_branch _ _ _ _ _ _ _ paidKids (sub.trans subset_union_right)) ?_)
  exact (card_le_card sdiff_subset).trans (card_biUnion_le (s := range (2^d))
    (t := fun j => (kids j).nodes \ S))

lemma large (d : ℕ) : d+1 ≤ 2^d := by
  induction d with
  | zero => decide
  | succ d ih => rw [pow_succ]; omega

lemma account (d t a c : ℕ) (hd : 0 < d)
    (h : c + 2^d * (6 + 2*(t+1)) ≤ 2^d * ((2*a+9)*2^t)) :
    6*(2^d-1) + 2*t + 2*((2^d-1)*2^t) + c + 6 + 2*(d+t+1) ≤
      (2*(a+1)+9)*2^(d+t) := by
  have pow := large d
  have pos := Nat.two_pow_pos d
  have q := Nat.mul_le_mul_right t (show 2 ≤ 2^d by omega)
  have dec : 2^d - 1 + 1 = 2^d := by omega
  have eq := congrArg (fun u => u * 2^t) dec
  dsimp only at eq
  rw [Nat.add_mul,one_mul] at eq
  rw [pow_add]
  linarith only [h,q,pow,dec,eq,Nat.two_pow_pos t]

theorem cost_block (h s l : ℕ) (ds : List ℕ) (positive : ∀ d ∈ ds, 0 < d) :
    (block h s l ds).cost (pool h) + 6 + 2*(ds.sum+1) ≤ (2*ds.length+9)*2^ds.sum := by
  induction ds generalizing s l with
  | nil =>
    have test := question (pool h) (.cell l) (fun b => finish h (l+1) b)
    rw [paid (suffix h (l+1) false),paid (suffix h (l+1) true)] at test
    rw [block,List.length_nil,List.sum_nil]
    omega
  | cons d ds ih =>
    let kids := fun j => block h (s+d) (l + j*2^ds.sum) ds
    let costAt := fun j => (kids j).cost (pool h)
    have rec (j) : costAt j + (6+2*(ds.sum+1)) ≤ (2*ds.length+9)*2^ds.sum := by
      rw [← Nat.add_assoc]
      exact ih _ _ fun a ha => positive a (List.mem_cons_of_mem _ ha)
    have z := sum_le_card_nsmul (range (2^d)) (fun j => costAt j + (6+2*(ds.sum+1)))
      ((2*ds.length+9)*2^ds.sum) (fun j _ => rec j)
    rw [sum_add_distrib,sum_const,card_range] at z
    rw [block,List.length_cons,List.sum_cons]
    have e := cost_children (pool h) h s l d ds.sum kids Subset.rfl
    exact (Nat.add_le_add_right (Nat.add_le_add_right e 6) _).trans
      (account _ _ _ _ (positive d List.mem_cons_self) z)

theorem inventory (ds : List ℕ) (positive : ∀ d ∈ ds, 0 < d) :
    (program ds).nodes.card + 4 ≤ (2*ds.length+11)*2^ds.sum := by
  have a := extra (program ds) ∅ (pool (2^ds.sum))
  rw [cost,sdiff_empty,union_empty,sdiff_empty] at a
  have b := pool_size (2^ds.sum)
  have c := cost_block (2^ds.sum) 0 0 ds positive
  rw [← program] at c
  have eq : (2*ds.length+11)*2^ds.sum = (2*ds.length+9)*2^ds.sum + 2*2^ds.sum := by ring
  omega

#print axioms inventory
end
end Threshold.Tree
