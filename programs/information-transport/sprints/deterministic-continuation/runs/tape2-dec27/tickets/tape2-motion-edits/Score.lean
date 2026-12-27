import Std

/- Accounting for disjoint certified blocks. E = distinct edited sites,
   D = marker differences. A site's two roles need not agree. -/
namespace BlockScore

structure Counts where
  E : Nat
  D : Nat

def score (ell : Nat) (x : Counts) := min x.E (ell * x.D)
def pairCount (x : Counts) := min x.E x.D
def total (f : Counts → Nat) (blocks : List Counts) := (blocks.map f).sum

private theorem one (x : Counts) {ell : Nat} (positive : 0 < ell) :
    score ell x ≤ ell * pairCount x := by
  unfold score pairCount
  by_cases h : x.E ≤ x.D
  · rw [Nat.min_eq_left h]
    have c := Nat.mul_le_mul_right x.E (show 1 ≤ ell from positive)
    rw [Nat.one_mul] at c
    exact Nat.le_trans (Nat.min_le_left _ _) c
  · rw [Nat.min_eq_right (show x.D ≤ x.E from by omega)]
    exact Nat.min_le_right _ _

private theorem sums (blocks : List Counts) {ell b : Nat} (positive : 0 < ell)
    (fit : ∀ x ∈ blocks, x.E ≤ b) :
    total (score ell) blocks ≤ total Counts.E blocks ∧
    total (score ell) blocks ≤ ell * total pairCount blocks ∧
    total (score ell) blocks ≤ blocks.length * b := by
  induction blocks with
  | nil => simp [total]
  | cons x xs ih =>
    obtain ⟨he, hm, hn⟩ := ih fun y hy => fit y (List.mem_cons_of_mem _ hy)
    have a : score ell x ≤ x.E := Nat.min_le_left _ _
    have c := one x positive
    have d := fit x (by simp)
    simp only [total, List.map_cons, List.sum_cons, List.length_cons, Nat.mul_add,
      Nat.add_mul, Nat.one_mul] at *
    omega

/-- A tile above threshold certifies three counts even with uneven blocks. -/
theorem charged (blocks : List Counts) {h ell b : Nat} (positive : 0 < ell)
    (fit : ∀ x ∈ blocks, x.E ≤ b) (enough : h ≤ total (score ell) blocks) :
    h ≤ total Counts.E blocks ∧ h ≤ ell * total pairCount blocks ∧
    h ≤ blocks.length * b := by
  obtain ⟨he, hm, hn⟩ := sums blocks positive fit
  omega

/-- Price only regular exterior blocks. Each may encode either marked
    initial differences or the edited list and immutable gap relations. -/
theorem unmarked (blocks : List Counts) (G ell h : Nat) (bits : Counts → Nat)
    (first : ∀ x ∈ blocks, bits x ≤ G * (1 + ell * x.D))
    (second : ∀ x ∈ blocks, bits x ≤ G * (1 + x.E))
    (low : total (score ell) blocks < h) :
    total bits blocks ≤ G * (blocks.length + h) := by
  have bound : total bits blocks ≤ G * (blocks.length + total (score ell) blocks) := by
    clear low
    induction blocks with
    | nil => simp [total]
    | cons x xs ih =>
      have cost : bits x ≤ G * (1 + score ell x) := by
        unfold score
        by_cases a : x.E ≤ ell * x.D
        · rw [Nat.min_eq_left a]
          exact second x (by simp)
        · rw [Nat.min_eq_right (by omega)]
          exact first x (by simp)
      have rest := ih (fun y hy => first y (List.mem_cons_of_mem _ hy))
        (fun y hy => second y (List.mem_cons_of_mem _ hy))
      simp only [total, List.map_cons, List.sum_cons, List.length_cons, Nat.mul_add] at *
      omega
  exact Nat.le_trans bound (Nat.mul_le_mul_left G (by omega))

#print axioms charged
#print axioms unmarked
end BlockScore
