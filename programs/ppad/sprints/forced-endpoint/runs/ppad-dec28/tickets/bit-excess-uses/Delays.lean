import Std

/-! Scalar lemmas used for the case of one nonlinear row in bounds.md.
    Sequences are reindexed at the start of the relevant interval.
    Extend recurrences as needed. Only values in the specified prefix
    are used for a repeated pair. -/
namespace ExcessDelays

theorem unary (g : Bool → Bool) (x : Bool) : g (g (g x)) = g x := by
  cases x <;> cases e : g true <;> cases h : g false <;> simp [e, h]

def block (f : Nat → Bool → Bool) (p s : Nat) : Nat → Bool → Bool
  | 0 => id
  | k+1 => fun x => f (s + k*p) (block f p s k x)

theorem block_eval (f : Nat → Bool → Bool) (p : Nat) (y : Nat → Bool)
    (rule : ∀ t, y (t+p) = f t (y t)) (s k : Nat) :
    y (s+k*p) = block f p s k (y s) := by
  induction k with
  | zero => simp [block]
  | succ k ih => rw [Nat.succ_mul, ← Nat.add_assoc, rule, ih, block]

theorem block_shift (f : Nat → Bool → Bool) (p s k B : Nat)
    (repeatF : ∀ t, f (t+B) = f t) :
    block f p (s+B) k = block f p s k := by
  induction k with
  | zero => rfl
  | succ k ih =>
      funext x
      simp only [block, ih, show s+B+k*p = s+k*p+B by omega, repeatF]

theorem driven (f : Nat → Bool → Bool) (p P : Nat) (y : Nat → Bool)
    (rule : ∀ t, y (t+p) = f t (y t))
    (period : ∀ t, f (t+P) = f t) (s : Nat) :
    y (s + 3*(P*p)) = y (s + P*p) := by
  have iter : ∀ k t, f (t+P*k) = f t := by
    intro k t
    induction k with
    | zero => simp
    | succ k ih => rw [Nat.mul_succ, ← Nat.add_assoc, period, ih]
  have same := block_shift f p s P (P*p) (fun t => iter p t)
  have next := block_shift f p (s+P*p) P (P*p) (fun t => iter p t)
  have advance := block_eval f p y rule
  rw [show s + 3*(P*p) = s+P*p+P*p+P*p by omega,
      advance (s+P*p+P*p) P, advance (s+P*p) P, advance s P, next, same]
  exact unary _ _

-- Finite classification of all odd-weight two-input tables.
def table (a b c d x y : Bool) :=
  if x then (if y then d else c) else (if y then b else a)

def directed (T : Bool → Bool → Bool) :=
  (∀ x y, (T x y).toNat ≤ x.toNat) ∨ (∀ x y, x.toNat ≤ (T x y).toNat) ∨
  (∀ x y, (T x y).toNat ≤ y.toNat) ∨ (∀ x y, y.toNat ≤ (T x y).toNat)

theorem classification :
    ∀ a b c d : Bool, (a ^^ b ^^ c ^^ d) = true →
    directed (table a b c d) ∨
    (∀ x y, table a b c d x y = !(x || y)) ∨
    (∀ x y, table a b c d x y = !(x && y)) := by
  unfold directed
  decide

/-- A decreasing count of at most m units has a plateau in m+1 blocks. -/
theorem plateau (m : Nat) (w : Nat → Nat) (cap : w 0 ≤ m)
    (step : ∀ i, w (i+1) ≤ w i) :
    ∃ i, i ≤ m ∧ w (i+1) = w i := by
  apply Classical.byContradiction
  intro h
  have drop : ∀ k, k ≤ m+1 → w k + k ≤ m := by
    intro k
    induction k with
    | zero => exact fun _ => cap
    | succ k ih =>
        intro hk
        have := ih (by omega)
        have := step k
        have ne : w (k+1) ≠ w k := fun eq => h ⟨k, by omega, eq⟩
        omega
  have := drop (m+1) (Nat.le_refl _)
  omega

def ones (y : Nat → Bool) (s : Nat) : Nat → Nat
  | 0 => 0
  | j+1 => ones y s j + (y (s+j)).toNat

theorem shift (y : Nat → Bool) (s p : Nat) :
    ones y (s+1) p + (y s).toNat = ones y s p + (y (s+p)).toNat := by
  induction p with
  | zero => simp [ones]
  | succ k ih =>
      rw [ones, ones, show s+1+k = s+(k+1) by omega]
      omega

theorem flat (y : Nat → Bool) (m p : Nat) (hp : p ≤ m)
    (mon : ∀ s, (y (s+p)).toNat ≤ (y s).toNat) :
    ∃ i, i ≤ m ∧ ∀ t, i*m ≤ t → t < (i+1)*m → y (t+p) = y t := by
  have cap : ∀ j, ones y 0 j ≤ j := by
    intro j
    induction j with
    | zero => exact Nat.le_refl _
    | succ k ih =>
        rw [ones]
        have h : (y (0+k)).toNat ≤ 1 := by cases y (0+k) <;> decide
        omega
  have anti : ∀ s t, s ≤ t → ones y t p ≤ ones y s p := by
    intro s t h
    induction h with
    | refl => exact Nat.le_refl _
    | @step t _ ih =>
        have := shift y t p
        have := mon t
        change ones y (t+1) p ≤ ones y s p
        omega
  obtain ⟨i, hi, eq⟩ := plateau m (fun j => ones y (j*m) p)
    (by simpa using Nat.le_trans (cap p) hp)
    (fun j => anti _ _ (by rw [Nat.succ_mul]; omega))
  change ones y ((i+1)*m) p = ones y (i*m) p at eq
  refine ⟨i, hi, ?_⟩
  intro t lt gt
  have := anti (i*m) t lt
  have := anti (t+1) ((i+1)*m) gt
  have := shift y t p
  have := mon t
  have same : (y (t+p)).toNat = (y t).toNat := by omega
  cases a : y (t+p) <;> cases b : y t <;> simp_all

theorem nor_period (y : Nat → Bool) (m p q : Nat) (hp : p ≤ m) (hq : q ≤ m)
    (rule : ∀ t, m ≤ t → y t = !(y (t-p) || y (t-q))) :
    ∀ t, 2*m ≤ t → y (t+p+q) = y t := by
  have rise : ∀ t, m ≤ t → y t = true → y (t+p+q) = true := by
    intro t ht onBit
    have ap := rule (t+p) (by omega)
    have aq := rule (t+q) (by omega)
    rw [Nat.add_sub_cancel, onBit] at ap aq
    rw [rule (t+p+q) (by omega), show t+p+q-p = t+q by omega, Nat.add_sub_cancel]
    simp [ap, aq]
  intro t ht
  cases h : y t with
  | true => exact rise t (by omega) h
  | false =>
      have prev := rule t (by omega)
      rw [h] at prev
      have alt : y (t-p) = true ∨ y (t-q) = true := by
        cases a : y (t-p) <;> cases b : y (t-q) <;> simp [a,b] at prev ⊢
      rw [rule (t+p+q) (by omega), show t+p+q-p = t+q by omega, Nat.add_sub_cancel]
      rcases alt with a | a
      · have h1 := rise (t-p) (by omega) a
        rw [show t-p+p+q = t+q by omega] at h1
        simp [h1]
      · have h1 := rise (t-q) (by omega) a
        rw [show t-q+p+q = t+p by omega] at h1
        simp [h1]

#print axioms driven
#print axioms classification
#print axioms flat
#print axioms nor_period
end ExcessDelays
