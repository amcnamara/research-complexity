import Std

namespace InvariantLift

-- Work in integer count units. The unrestricted layer answer is allowed
-- to be arbitrary unless its chosen weight is the real one.
def assembled (n k h d raw : Nat) (slice : Nat → Prop) : Prop :=
  ∃ w, w ≤ n ∧ w ≤ k ∧ h ≤ raw + 4*d*w + 2*d ∧ slice w

theorem layerGuard {n k h d raw canonical : Nat} {slice : Nat → Prop}
    (weight : k ≤ n)
    (forward : canonical ≤ raw + 2*d) (back : raw ≤ canonical + 2*d)
    (atWeight : slice k ↔ h ≤ canonical + 4*d*k) :
    assembled n k h d raw slice ↔ h ≤ canonical + 4*d*k := by
  constructor
  · rintro ⟨w, _, le, guard, bit⟩
    by_cases e : w = k
    · subst w
      exact atWeight.mp bit
    · have gap := Nat.mul_le_mul_left (4*d) (show w+1 ≤ k by omega)
      rw [Nat.mul_succ] at gap
      omega
  · intro yes
    exact ⟨k, weight, Nat.le_refl _, by omega, atWeight.mpr yes⟩

theorem tiltBounds {n d k : Nat} (hd : 0 < d) (le : k ≤ n) :
    4*d*k < 10*(n+1)*d ∧ 10*(n+1)*d ≤ 16*(n+1)*d + 4*d*k := by
  have hk := Nat.mul_le_mul_left (4*d) le
  rw [Nat.mul_assoc 4 d n, Nat.mul_comm d n] at hk
  rw [Nat.mul_assoc 10, Nat.mul_assoc 16, Nat.succ_mul n d]
  omega

-- The same comparison level is used at every score address.
theorem lastHit (hit : Nat → Prop) (base : hit 0)
    (nested : ∀ i j, i ≤ j → hit j → hit i) (m : Nat) :
    ∃ a, a ≤ m ∧ ∀ i, i ≤ m → (hit i ↔ i ≤ a) := by
  induction m with
  | zero =>
    refine ⟨0, by omega, ?_⟩
    intro i h
    have : i = 0 := by omega
    subst i
    simp [base]
  | succ m ih =>
    by_cases top : hit (m+1)
    · refine ⟨m+1, by omega, ?_⟩
      intro i h
      exact ⟨fun _ => h, fun _ => nested i _ h top⟩
    · obtain ⟨a, ha, good⟩ := ih
      refine ⟨a, by omega, ?_⟩
      intro i h
      by_cases small : i ≤ m
      · exact good i small
      · have : i = m+1 := by omega
        subst i
        exact ⟨fun b => (top b).elim, fun le => by omega⟩

theorem sameCapacity (hit : Nat → Prop) {f K : Nat} (bit : f ≤ 1)
    (base : hit 0) (top : ¬hit (2*K))
    (nested : ∀ i j, i ≤ j → hit j → hit i)
    (paired : ∀ i, i < 2*K → i % 2 ≠ f → (hit i ↔ hit (i+1))) :
    ∃ r, r < K ∧ ∀ i, hit i ↔ i ≤ 2*r+f := by
  obtain ⟨a, ha, good⟩ := lastHit hit base nested (2*K)
  have yes : hit a := (good a ha).mpr (Nat.le_refl _)
  have lt : a < 2*K := by
    by_cases eq : a = 2*K
    · exact (top (eq ▸ yes)).elim
    · omega
  have parity : a % 2 = f := by
    by_cases same : a % 2 = f
    · exact same
    · have h := (paired a lt same).mp yes
      have := (good (a+1) (by omega)).mp h
      omega
  refine ⟨a/2, by omega, ?_⟩
  intro i
  have eq : 2*(a/2)+f = a := by omega
  rw [eq]
  by_cases small : i ≤ 2*K
  · exact good i small
  · exact ⟨fun h => (top (nested _ i (by omega) h)).elim, fun h => by omega⟩

theorem rankUnique {r s f : Nat}
    (agree : ∀ i, i ≤ 2*r+f ↔ i ≤ 2*s+f) : r = s := by
  have l := (agree (2*r+f)).mp (Nat.le_refl _)
  have h := (agree (2*s+f)).mpr (Nat.le_refl _)
  omega

#print axioms layerGuard
#print axioms tiltBounds
#print axioms lastHit
#print axioms sameCapacity
#print axioms rankUnique
end InvariantLift
