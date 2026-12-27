import Std

/- Hour eight. Only the arithmetic and logical reduction are formalized here.
   A n k means that a single graph at size n realizes k starts of each sign. -/
namespace DegreeDips

def cost (B k : Nat) := 2 * B * k + 5

def Transfer (A : Nat → Nat → Prop) (D B K : Nat) : Prop :=
  ∀ n m k h, 0 < k → 0 < h → cost B k ≤ n → cost B h ≤ m →
    min k K = min h K → (D = 1 → k ≤ 2 → n % 2 = m % 2) → (A n k ↔ A m h)

def rep (S n : Nat) := if S % 2 = n % 2 then S else S + 1
def through (P : Nat → Prop) (N : Nat) := ∃ n, 0 < n ∧ n ≤ N ∧ P n
def small (A : Nat → Nat → Prop) (B K s : Nat) (f : Nat → Nat) (n : Nat) :=
  if n ≤ s then A n (f n) else A (rep (cost B K) n) (min (f n) K)

variable {A : Nat → Nat → Prop} {B K D : Nat}

theorem cost_mono {k h : Nat} (le : k ≤ h) : cost B k ≤ cost B h :=
  Nat.add_le_add_right (Nat.mul_le_mul_left _ le) _

theorem parity (S n : Nat) : S ≤ rep S n ∧ rep S n ≤ S+1 ∧ n%2 = rep S n % 2 := by
  unfold rep
  split <;> omega

theorem dense (tr : Transfer A D B K) (cap : 3 ≤ K)
    (down : ∀ n k h, h ≤ k → A n k → A n h)
    (hit : A (cost B K) K) {n k : Nat}
    (big : cost B K ≤ n) (low : cost B k ≤ n) : A n k := by
  have mx : cost B (max K k) ≤ n := by
    rcases Nat.le_total k K with h | h
    · simpa [Nat.max_eq_left h] using big
    · simpa [Nat.max_eq_right h] using low
  have aux := tr n (cost B K) (max K k) K (by omega) (by omega) mx
    (Nat.le_refl _) (by omega) (by omega)
  exact down n _ k (by omega) (aux.mpr hit)

theorem sparse (tr : Transfer A D B K) (cap : 3 ≤ K)
    (down : ∀ n k h, h ≤ k → A n k → A n h)
    (zero : ∀ n, 0 < n → A n 0)
    (miss : ¬ A (cost B K) K) {n : Nat} (big : cost B K ≤ n) (k : Nat) :
    A n k ↔ A (rep (cost B K) n) (min k K) := by
  obtain ⟨ge,_,par⟩ := parity (cost B K) n
  have pos : 0 < cost B K := by unfold cost; omega
  by_cases z : k = 0
  · subst k
    simpa using (iff_of_true (zero n (by omega)) (zero (rep (cost B K) n) (by omega)))
  have red : A n k ↔ A n (min k K) := by
    refine ⟨down n k _ (by omega), ?_⟩
    intro h
    by_cases le : k ≤ K
    · rwa [Nat.min_eq_left le] at h
    rw [Nat.min_eq_right (by omega : K ≤ k)] at h
    exact False.elim (miss ((tr n _ K K (by omega) (by omega) big
      (Nat.le_refl _) rfl (by omega)).mp h))
  have hcost : cost B (min k K) ≤ cost B K := cost_mono (Nat.min_le_right _ _)
  exact red.trans (tr _ _ _ _ (by omega) (by omega)
    (Nat.le_trans hcost big) (Nat.le_trans hcost ge) rfl (fun _ _ => par))

theorem inclusive (tr : Transfer A D B K) (cap : 3 ≤ K)
    (down : ∀ n k h, h ≤ k → A n k → A n h)
    (zero : ∀ n, 0 < n → A n 0)
    (f : Nat → Nat) (s N : Nat) (big : cost B K ≤ s) (low : cost B (f s) ≤ s) :
    through (small A B K s f) N ↔ through (fun n => A n (f n)) N := by
  by_cases hit : A (cost B K) K
  · by_cases endEarly : N ≤ s
    · unfold through
      apply exists_congr
      intro n
      by_cases le : n ≤ N
      · simp [small, Nat.le_trans le endEarly]
      · simp [le]
    have hs := dense tr cap down hit big low
    have pos : 0 < s := by unfold cost at big; omega
    exact iff_of_true ⟨s, pos, by omega, by simpa [small] using hs⟩
      ⟨s, pos, by omega, hs⟩
  unfold through
  apply exists_congr
  intro n
  by_cases early : n ≤ s
  · simp [small, early]
  simp only [small, if_neg early]
  exact and_congr_right fun _ => and_congr_right fun _ =>
    (sparse tr cap down zero hit (by omega : cost B K ≤ n) (f n)).symm

#print axioms dense
#print axioms sparse
#print axioms inclusive
end DegreeDips
