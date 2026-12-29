import Std

/- Unit trial and cut costs. Double *all* weights after each unsuccessful
   operation so all stored masses are natural numbers. -/
namespace Checkpoint

abbrev Weights := Nat → Nat
def total (w : Weights) : Nat → Nat
  | 0 => 0
  | i+1 => total w i + w i

def Heavy (L : Nat) (w : Weights) (i : Nat) := i < L ∧ total w L ≤ 4 * w i

def Balanced (L : Nat) (w : Weights) (k : Nat) :=
  0 < k ∧ k < L ∧ total w L ≤ 4 * total w k ∧ 4 * total w k ≤ 3 * total w L

def Gap (L : Nat) (w : Weights) (k : Nat) :=
  ∀ i j, i < k → k ≤ j → j < L → 0 < w j → 2 * w i ≤ w j

/-- With no heavy candidate, a balanced cut remains that does not already
    satisfy the geometric separation forced by a prior query. -/
theorem choose (L : Nat) (w : Weights) (pos : 0 < total w L) :
    (∃ i, Heavy L w i) ∨ ∃ k, Balanced L w k ∧ ¬ Gap L w k := by
  by_cases h : ∃ i, Heavy L w i
  · exact .inl h
  right
  have light (i) (hi : i < L) : 4 * w i < total w L :=
    Nat.lt_of_not_le fun bad => h ⟨i, hi, bad⟩
  apply Classical.byContradiction
  intro bad
  have prior (k) (hk : Balanced L w k) : Gap L w k :=
    Classical.byContradiction fun no => bad ⟨k, hk, no⟩
  have step (k) (hk : k ≤ L) :
      4 * total w k ≤ 3 * total w L ∧
      ∀ j, k ≤ j → j < L → 0 < w j → 4 * total w k ≤ total w L + 4 * w j := by
    induction k with
    | zero => simp [total]
    | succ k ih =>
      obtain ⟨low, later⟩ := ih (by omega)
      have now : 4 * total w (k+1) ≤ 3 * total w L := by
        rw [total]
        by_cases live : 0 < w k
        · have := later k (by omega) hk live
          have := light k hk
          omega
        · omega
      refine ⟨now, ?_⟩
      intro j hj small live
      by_cases enough : total w L ≤ 4 * total w (k+1)
      · have sep := prior (k+1) ⟨by omega, by omega, enough, now⟩
          k j (by omega) hj small live
        by_cases yes : 0 < w k
        · have := later k (by omega) hk yes
          rw [total]
          omega
        · have := later j (by omega) small live
          rw [total]
          omega
      · omega
  have := (step L (Nat.le_refl L)).1
  omega

def discard (w : Weights) (i : Nat) : Weights :=
  fun j => if j = i then 0 else 2*w j

def no (w : Weights) (k : Nat) : Weights :=
  fun j => if j < k then 2*w j else 0

def yes (w : Weights) (k : Nat) : Weights :=
  fun j => if j < k then w j else 2*w j

theorem sums (w : Weights) (k L : Nat) :
    total (discard w k) L + (if k < L then 2*w k else 0) = 2 * total w L ∧
    total (no w k) L = 2 * total w (min k L) ∧
    total (yes w k) L + total w (min k L) = 2 * total w L := by
  induction L with
  | zero => simp [total]
  | succ L ih =>
    obtain ⟨a,b,c⟩ := ih
    rw [total, total, total, total]
    simp only [discard, no, yes] at *
    rcases Nat.lt_trichotomy k L with h|h|h
    · rw [Nat.min_eq_left (show k ≤ L+1 by omega)]
      rw [Nat.min_eq_left (Nat.le_of_lt h)] at b c
      simp only [if_neg (show L ≠ k by omega), if_neg (show ¬L < k by omega),
        if_pos (show k < L+1 by omega)]
      rw [if_pos h] at a
      omega
    · subst k
      rw [Nat.min_eq_left (show L ≤ L+1 by omega)]
      rw [Nat.min_self] at b c
      simp only [if_true, if_neg (Nat.lt_irrefl L), if_pos (Nat.lt_succ_self L)] at *
      omega
    · rw [Nat.min_eq_right h]
      rw [Nat.min_eq_right (Nat.le_of_lt h)] at b c
      simp only [if_neg (show L ≠ k by omega), if_pos h, if_neg (show ¬k < L+1 by omega),
        if_neg (show ¬k < L by omega), total] at *
      omega

inductive Move (L J : Nat) (w : Weights) : Weights → Nat → Prop
  | fail (i : Nat) (heavy : Heavy L w i) (wrong : i ≠ J) : Move L J w (discard w i) 0
  | neg (k : Nat) (bal : Balanced L w k) (later : J < k) : Move L J w (no w k) 0
  | pos (k : Nat) (bal : Balanced L w k) : Move L J w (yes w k) (if J < k then 1 else 0)

variable {L J i k e : Nat} {w w' : Weights}

theorem shrink (t : Move L J w w' e) :
    4 * total w' L ≤ 7 * total w L ∧ 2 * w J ≤ 2^e * w' J := by
  cases t with
  | fail i heavy wrong =>
    have a := (sums w i L).1
    rw [if_pos heavy.1] at a
    have := heavy.2
    refine ⟨by omega, ?_⟩
    simp [discard, Ne.symm wrong]
  | neg k bal later =>
    have a := (sums w k L).2.1
    rw [Nat.min_eq_left (Nat.le_of_lt bal.2.1)] at a
    have := bal.2.2.2
    refine ⟨by omega, ?_⟩
    simp [no, later]
  | pos k bal =>
    have a := (sums w k L).2.2
    rw [Nat.min_eq_left (Nat.le_of_lt bal.2.1)] at a
    have := bal.2.2.1
    refine ⟨by omega, ?_⟩
    by_cases later : J < k <;> simp [yes, later]

theorem preserve (t : Move L J w w' e) (g : Gap L w k) : Gap L w' k := by
  intro i j hi hj small live
  have ord : i < j := by omega
  cases t with
  | fail a _ _ =>
    simp only [discard] at live ⊢
    split at live
    · omega
    · have := g i j hi hj small (by omega)
      split <;> omega
  | neg a _ _ =>
    simp only [no] at live ⊢
    split at live
    · have := g i j hi hj small (by omega)
      split <;> omega
    · omega
  | pos a _ =>
    simp only [yes] at live ⊢
    have := g i j hi hj small (by split at live <;> omega)
    split <;> split <;> omega

def Ordered (L : Nat) (w : Weights) :=
  ∀ i j, i < j → j < L → 0 < w j → w i ≤ w j

theorem ordered_step (t : Move L J w w' e) (ord : Ordered L w) : Ordered L w' := by
  intro i j hi hj live
  cases t with
  | fail a _ _ =>
    simp only [discard] at live ⊢
    have := ord i j hi hj (by split at live <;> omega)
    split at live <;> split <;> omega
  | neg a _ _ =>
    simp only [no] at live ⊢
    have := ord i j hi hj (by split at live <;> omega)
    split at live <;> split <;> omega
  | pos a _ =>
    simp only [yes] at live ⊢
    have := ord i j hi hj (by split at live <;> omega)
    split <;> split <;> omega

theorem positive_gap (ord : Ordered L w) : Gap L (yes w k) k := by
  intro i j hi hj small live
  simp only [yes, hi, Nat.not_lt.mpr hj, if_false, if_true] at live ⊢
  exact Nat.mul_le_mul_left 2 (ord i j (by omega) small (by omega))

theorem negative_gap : Gap L (no w k) k := by
  intro i j _ hj _ live
  simp [no, Nat.not_lt.mpr hj] at live

theorem upper (w : Weights) (j L : Nat) (small : j < L) : w j ≤ total w L := by
  induction L with
  | zero => omega
  | succ a ih =>
    rw [total]
    by_cases same : j = a
    · rw [same]
      omega
    · have := ih (by omega)
      omega

inductive Run (L J : Nat) : Weights → Nat → Nat → Prop
  | start : Run L J (fun _ => 1) 0 0
  | step {w w' : Weights} {e a d : Nat} (prev : Run L J w a d) (op : Move L J w w' e) :
      Run L J w' (a+1) (d+e)

theorem units (L : Nat) : total (fun _ => 1) L = L := by
  induction L <;> simp_all [total]

theorem account {a d : Nat} (run : Run L J w a d) :
    4^a * total w L ≤ 7^a * L ∧ 2^a ≤ 2^d * w J := by
  induction run with
  | start => simp [units]
  | @step w₀ w₁ cost a d _ op ih =>
    obtain ⟨dec, inc⟩ := shrink op
    constructor
    · calc
        _ = 4^a * (4 * total w₁ L) := by rw [Nat.pow_succ, Nat.mul_assoc]
        _ ≤ 4^a * (7 * total w₀ L) := Nat.mul_le_mul_left _ dec
        _ = 7 * (4^a * total w₀ L) := by ac_rfl
        _ ≤ 7 * (7^a * L) := Nat.mul_le_mul_left _ ih.1
        _ = _ := by rw [Nat.pow_succ]; ac_rfl
    · calc
        _ = 2^a * 2 := Nat.pow_succ _ _
        _ ≤ 2^d * w₀ J * 2 := Nat.mul_le_mul_right 2 ih.2
        _ = 2^d * (2 * w₀ J) := by ac_rfl
        _ ≤ 2^d * (2^cost * w₁ J) := Nat.mul_le_mul_left _ inc
        _ = _ := by rw [Nat.pow_add, Nat.mul_assoc]

theorem budget {a d : Nat} (h : J < L) (run : Run L J w a d) :
    8^a ≤ 2^d * L * 7^a := by
  obtain ⟨dec, inc⟩ := account run
  calc
    _ = 4^a * 2^a := by rw [← Nat.mul_pow]
    _ ≤ 4^a * (2^d * w J) := Nat.mul_le_mul_left _ inc
    _ = 2^d * (4^a * w J) := by ac_rfl
    _ ≤ 2^d * (4^a * total w L) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (upper _ _ _ h))
    _ ≤ 2^d * (7^a * L) := Nat.mul_le_mul_left _ dec
    _ = _ := by ac_rfl

theorem available {a d : Nat} (h : J < L) (run : Run L J w a d) :
    (∃ i, Heavy L w i) ∨ ∃ k, Balanced L w k ∧ ¬ Gap L w k := by
  have inc := (account run).2
  have live : 0 < w J := by
    by_cases hz : w J = 0
    · rw [hz, Nat.mul_zero] at inc
      have : 0 < 2^a := Nat.pow_pos (by decide)
      omega
    · omega
  exact choose _ _ (Nat.lt_of_lt_of_le live (upper _ _ _ h))

theorem ordered {a d : Nat} (run : Run L J w a d) : Ordered L w := by
  induction run with
  | start => exact fun _ _ _ _ _ => Nat.le_refl _
  | step _ op ih => exact ordered_step op ih

#print axioms ordered
#print axioms choose
#print axioms shrink
#print axioms preserve
#print axioms positive_gap
#print axioms negative_gap
#print axioms available
#print axioms budget
end Checkpoint
