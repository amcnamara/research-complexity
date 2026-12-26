import Amortized
import Proposals
import Interleaved

/-! Joint lower bound for exact mutual endpoints. No assumption on the
number of labels beyond finiteness, no fixed output at either sign. -/
namespace Joint
open Residual Pointers Extra Agreement Decoding GroupsBound Finset
open scoped Classical
noncomputable section

variable {V : Type} [Fintype V] {t q r n a b : ℕ}
variable {tag : V → Tag t} {s p : Pointer V t} {R T : Log V t}

theorem key_forced (v : V) (c : Record V t) (x : Input t)
    (ne : groupedFlow tag s p v c x ≠ 0) :
    record tag s p v x = c ∧ flow s p x v ≠ 0 := by
  by_cases e : record tag s p v x = c
  · exact ⟨e,by simpa [groupedFlow,e] using ne⟩
  simp [groupedFlow,e] at ne

variable (hs : Budget tag q s R) (hp : Budget tag q p T)
include hs hp

theorem zero_key (v : V) (c : Record V t) {G : List (Group t)}
    (split : SplitRows (a+2) G) (num : G.length = b+3) (cost : 3*q < a*b)
    (all : ∀ x, groupedFlow tag s p v c x ≠ 0 → ¬ EmptyHull (tag v) (names tag v c) x) :
    ∑ x, weight H G univ 1 x * groupedFlow tag s p v c x = 0 := by
  by_cases ex : ∃ x, groupedFlow tag s p v c x ≠ 0
  · obtain ⟨x,ne⟩ := ex
    have yes := all x ne
    unfold EmptyHull at yes
    push_neg at yes
    obtain ⟨u,inside,ok⟩ := yes
    refine grouped (by simp [names]) split num cost _ _ (observe hs hp v c)
      (expand tag s p R T v c) (u := u) ?_
    intro y hy
    have a := (key_forced v c x ne).1
    have b := (key_forced v c y hy).1
    have same := same_record tag s p v (a.trans b.symm)
    rw [a] at same
    unfold Valid
    rw [← same.hull_eq inside]
    exact ok
  push_neg at ex
  simp [ex]

variable (root : V) (source : ∀ x, flow s p x root = -1)
include source

/-- Find a key with nonzero flow somewhere and no valid hull member.
No decoder is needed for this statement. -/
theorem initial (cost : 3*q < a*b) (size : (a+3)*(b+3) ≤ t) :
    ∃ v, v ≠ root ∧ ∃ c x, groupedFlow tag s p v c x ≠ 0 ∧
      EmptyHull (tag v) (names tag v c) x := by
  by_contra no
  obtain ⟨G,len,split,_⟩ := allocate (a+2) (b+3) (univ : Group t)
    (by rw [card_univ,Fintype.card_fin,Nat.mul_comm]; exact size)
  have zero : ∑ x, ∑ v ∈ univ.erase root, ∑ c,
      weight H G univ 1 x * groupedFlow tag s p v c x = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    intro v hv
    have ne := (mem_erase.mp hv).1
    rw [sum_comm]
    apply sum_eq_zero
    intro c _
    exact zero_key hs hp v c split len cost (fun x nz h => no ⟨v,ne,c,x,nz,h⟩)
  have balance (x : Input t) : ∑ v ∈ univ.erase root, ∑ c, groupedFlow tag s p v c x = 1 := by
    have h := balance_answers s p (fun v _ => tag v) root x (source x)
    simpa [groupedFlow,part,← sum_mul] using h
  simp_rw [← mul_sum,balance,mul_one] at zero
  exact nonzero_mass split univ 1 (by decide) zero

/-- The two proposed names and the three views may even choose the tree.
The sign and the row logs are not supplied. -/
theorem informed_bound (cost : 3*q < a*b) (size : (a+3)*(b+3) ≤ t)
    (choose : V → Record V t → Mixed t n r)
    (correct : ∀ v x, v ≠ root → flow s p x v ≠ 0 →
      Valid x (evaluate (choose v (record tag s p v x)) x)) :
    4^(t-3*q-r-n-2) ≤ 2^(n+1) * 3^(t-3*q-r-n-2) := by
  obtain ⟨v,ne,c,x,nz,empty⟩ := initial hs hp root source cost size
  let g := signed tag s p R T v c
  have lim : Limited (tag v) (names tag v c) ∅ x (3*q) g := by
    intro l
    obtain ⟨S,sz,see⟩ := observe hs hp v c l
    refine ⟨S,sz,?_⟩
    intro y z hy hz rows
    exact see y z (hy.1.1.symm.trans hz.1.1)
      (fun u hu => (hy.1.2 u hu).symm.trans (hz.1.2 u hu)) rows
  rw [expand tag s p R T] at nz
  refine mixed_bound (choose v c) (by simp [names]) empty lim nz ?_
  intro y _ hn
  have atY : groupedFlow tag s p v c y ≠ 0 := by rw [expand tag s p R T]; exact hn
  obtain ⟨e,h⟩ := key_forced v c y atY
  rw [← e]
  exact correct v y ne h

variable (choose : V → View t → Mixed t n r)
variable (correct : ∀ v x, v ≠ root → flow s p x v ≠ 0 →
  Valid x (evaluate (choose v (readAt x (tag v))) x))
include correct

theorem tradeoff (cost : 3*q < a*b) (size : (a+3)*(b+3) ≤ t) :
    4^(t-3*q-r-n-2) ≤ 2^(n+1) * 3^(t-3*q-r-n-2) ∧ 2*t ≤ 6*q+2*r+7*n+8 := by
  have bound := informed_bound hs hp root source cost size (fun v c => choose v c.2.2.1) correct
  have le := GroupsBound.linear (t := t-3*q-r) bound
  exact ⟨bound,by omega⟩

theorem joint_linear :
    2*t ≤ 12*q+2*r+7*n+46 ∧ 2*t ≤ 7*(2*q+r+n)+46 := by
  by_cases e : (q+1+3)*(3+3) ≤ t
  · have h := (tradeoff hs hp root source choose correct (a := q+1) (b := 3)
      (by omega) e).2
    omega
  omega

#print axioms Joint.initial
#print axioms Joint.informed_bound
#print axioms Joint.tradeoff
#print axioms Joint.joint_linear
end
end Joint
