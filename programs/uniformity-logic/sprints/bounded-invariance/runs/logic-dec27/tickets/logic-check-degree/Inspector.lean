import Std

namespace DegreeQuery

def floorSize (B k : Nat) := 2*B*k + 5

/-- Exactly the transfer needed for YES and NO answers at large sizes. -/
def Transfer (A : Nat → Nat → Prop) (D B K : Nat) : Prop :=
  ∀ n m k h, 0 < k → 0 < h → floorSize B k ≤ n → floorSize B h ≤ m →
    min k K = min h K → (D = 1 → k ≤ 2 → n%2 = m%2) → (A n k ↔ A m h)

def adjust (D n k m : Nat) :=
  if D = 1 ∧ k ≤ 2 ∧ n%2 ≠ m%2 then m+1 else m

/-- The last argument is the actual threshold at n. No value of the
    threshold function on a smaller input is consulted. -/
def target (D B K n k : Nat) :=
  if k = 0 then (1,0)
  else if floorSize B k ≤ n then
    let h := min k K
    (adjust D n k (floorSize B h),h)
  else (n,k)

variable {A : Nat → Nat → Prop} {D B K : Nat}

theorem correct (transfer : Transfer A D B K) (cap : 3 ≤ K)
    (zero : ∀ n, 0 < n → A n 0) (n k : Nat) (pos : 0 < n) :
    A n k ↔ A (target D B K n k).1 (target D B K n k).2 := by
  unfold target
  by_cases z : k = 0
  · subst k
    simp only [if_true]
    exact iff_of_true (zero n pos) (zero 1 (by decide))
  simp only [if_neg z]
  by_cases enough : floorSize B k ≤ n
  · simp only [if_pos enough]
    apply transfer n _ k _ (by omega) (by omega) enough
    · unfold adjust
      split <;> omega
    · omega
    · intro deg small
      unfold adjust
      split <;> omega
  · simp [enough]

def inspected (P : Nat → Nat → Prop) (D B K : Nat) (f : Nat → Nat) (n : Nat) :=
  0 < n ∧ P (target D B K n (f n)).1 (target D B K n (f n)).2

theorem exactSize (transfer : Transfer A D B K) (cap : 3 ≤ K)
    (zero : ∀ n, 0 < n → A n 0) (f : Nat → Nat) (n : Nat) :
    inspected A D B K f n ↔ 0 < n ∧ A n (f n) := by
  constructor
  · rintro ⟨pos,pass⟩
    exact ⟨pos,(correct transfer cap zero n _ pos).mpr pass⟩
  · rintro ⟨pos,pass⟩
    exact ⟨pos,(correct transfer cap zero n _ pos).mp pass⟩

theorem scan (transfer : Transfer A D B K) (cap : 3 ≤ K)
    (zero : ∀ n, 0 < n → A n 0) (f : Nat → Nat) (N : Nat) :
    (∃ n ≤ N, inspected A D B K f n) ↔ (∃ n ≤ N, 0 < n ∧ A n (f n)) := by
  simp only [exactSize transfer cap zero]

/-- A finite exception bound is used only in the cost proof. -/
theorem bounded (D B K : Nat) (f : Nat → Nat)
    (slow : ∃ t, ∀ n > t, floorSize B (f n) ≤ n) :
    ∃ C, ∀ n, (target D B K n (f n)).1 ≤ C := by
  obtain ⟨t,late⟩ := slow
  refine ⟨max t (floorSize B K+1), ?_⟩
  intro n
  have le : floorSize B (min (f n) K) ≤ floorSize B K :=
    Nat.add_le_add_right (Nat.mul_le_mul_left _ (Nat.min_le_right _ _)) _
  unfold target
  split
  · simp only
    unfold floorSize
    omega
  · split
    · simp only [adjust]
      split <;> omega
    · simp only
      have := late n
      omega

theorem saturated (transfer : Transfer A D B K) (cap : 3 ≤ K) {n k : Nat}
    (large : floorSize B k ≤ n) (high : K ≤ k) :
    A n k ↔ A (floorSize B K) K :=
  transfer n _ k K (by omega) (by omega) large (Nat.le_refl _) (by omega) (by omega)

/-- The square-root ceiling u is specified by exact integer inequalities. -/
theorem growth {B n u : Nat} (lo : (u-1)^2 < n) (hi : n ≤ u^2)
    (big : (8*B+5)^2 ≤ n) :
    8*B+5 ≤ u ∧ n.log2+1 ≤ 2*u ∧ ∀ k ≤ 2*u, floorSize B k ≤ n := by
  have huge : 8*B+5 ≤ u := by
    apply Nat.le_of_not_gt
    intro lt
    have := Nat.pow_lt_pow_left lt (by decide : 2 ≠ 0)
    omega
  have logBound : n.log2+1 ≤ 2*u := by
    have h : u^2 < 2^(2*u) := by
      rw [Nat.mul_comm 2 u,Nat.pow_mul]
      exact Nat.pow_lt_pow_left Nat.lt_two_pow_self (by decide)
    have hlog := Nat.le_log2 (n := n) (k := 2*u) (by omega)
    omega
  refine ⟨huge,logBound,?_⟩
  intro k hk
  let v := u-1
  have hv : u = v+1 := by unfold v; omega
  have estimate : (4*B+4)*v ≤ v^2 := by
    rw [Nat.pow_two]
    exact Nat.mul_le_mul_right _ (by omega)
  have h := Nat.mul_le_mul_left (2*B) hk
  rw [hv, Nat.mul_add, Nat.mul_one, Nat.mul_add, ← Nat.mul_assoc] at h
  have eq : 2*B*2 = 4*B := by omega
  rw [eq] at h
  rw [Nat.add_mul] at estimate
  change v^2 < n at lo
  unfold floorSize
  omega

theorem commonValue (transfer : Transfer A D B K) (cap : 3 ≤ K) (cost : K ≤ 2*B+1)
    {n u : Nat} (lo : (u-1)^2 < n) (hi : n ≤ u^2)
    (big : max ((8*B+5)^2) (2^(K-1)) ≤ n) :
    (A n (n.log2+1) ↔ A (floorSize B K) K) ∧
    (A n u ↔ A (floorSize B K) K) := by
  obtain ⟨num,lg⟩ := Nat.max_le.mp big
  obtain ⟨hu,hl,late⟩ := growth lo hi num
  have := (Nat.le_log2 (n := n) (k := K-1) (by omega)).mpr lg
  exact ⟨saturated transfer cap (late _ hl) (by omega),
         saturated transfer cap (late u (by omega)) (by omega)⟩

#print axioms growth
#print axioms commonValue

#print axioms correct
#print axioms exactSize
#print axioms scan
#print axioms bounded
#print axioms saturated
end DegreeQuery
