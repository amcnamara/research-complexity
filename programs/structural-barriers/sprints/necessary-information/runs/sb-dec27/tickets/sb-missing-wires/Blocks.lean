import Siblings

/-! Deterministic upper construction. Split off the entire first
aligned block of a complete sibling scan and keep just its head. -/

namespace PartialRead
open Slack.Scan Finset

def tail (i u : ℕ) : ℕ → List ℕ
  | 0 => []
  | m+1 => tail i u m ++ block (2^(u+m)) (sibling (i/2^(u+m)))

theorem pieces (i u m : ℕ) :
    order i u ++ tail i u m = order i (u+m) ∧
    (tail i u m).length + 2^u = 2^(u+m) := by
  induction m with
  | zero => simp [tail]
  | succ m ih =>
    rw [tail,← List.append_assoc,ih.1,Nat.add_succ,order,List.length_append,
      show (block (2^(u+m)) (sibling (i/2^(u+m)))).length = 2^(u+m) by simp [block],pow_succ]
    exact ⟨rfl,by omega⟩

theorem exact_order (i u m s : ℕ) (hi : i < 2^(u+m)) (allow : 2^u ≤ s+1) :
    (i :: tail i u m).Nodup ∧ 2^(u+m)-s ≤ (i :: tail i u m).length ∧
    ∀ a, a ∈ i :: tail i u m ↔ a = i ∨ (a < 2^(u+m) ∧ a ∉ block (2^u) (i/2^u)) := by
  obtain ⟨_,nd,cover⟩ := invariant i (u+m)
  rw [← (pieces i u m).1,List.nodup_append] at nd
  have introI : i ∈ order i u := List.mem_of_mem_head? (invariant i u).1
  refine ⟨List.nodup_cons.mpr ⟨nd.2.2 introI,nd.2.1⟩,?_,?_⟩
  · have := (pieces i u m).2
    rw [List.length_cons]
    omega
  intro a
  specialize cover a
  rw [← (pieces i u m).1,List.mem_append,member,Nat.div_eq_of_lt hi,Nat.mul_zero,
    Nat.zero_add,and_iff_right (Nat.zero_le _)] at cover
  rw [List.mem_cons,← (invariant i u).2.2 a]
  exact or_congr_right
    ⟨fun ha => ⟨cover.mp (Or.inr ha),fun bad => nd.2.2 bad ha⟩,
     fun h => (cover.mpr h.1).resolve_left h.2⟩

theorem exact_inventory (n u : ℕ) :
    (∑ k ∈ range n, (2*2^k + 2*2^(k+1))) + 2*2^n +
    (∑ k ∈ Ico u n, 2^k * (2 * 2^(n-k))) + 2 + 4 = (2*(n-u)+8)*2^n := by
  have segment (j : ℕ) :
      (∑ k ∈ Ico j n, 2^k * (2 * 2^(n-k))) = (n-j) * (2*2^n) := by
    rw [← show (∑ _k ∈ Ico j n, 2*2^n) = (n-j) * (2*2^n) by simp]
    exact sum_congr rfl fun k hk =>
      (per_scale (mem_Ico.mp hk).2 (Nat.two_pow_pos n)).2.2
  have h := inventory n
  rw [← Nat.Ico_zero_eq_range,segment 0] at h
  rw [segment u,← Nat.Ico_zero_eq_range]
  simp only [Nat.sub_zero] at h
  linarith

#print axioms exact_order
#print axioms exact_inventory
end PartialRead
