import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DistinctCounts

-- Absolute values majorize the signed terms. The discriminant stays squared.
def gap (x y : ℕ) := x-y+(y-x)
def factors (x : ℕ) (xs : List ℕ) := (xs.map (gap x)).prod
def disc : List ℕ → ℕ
  | [] => 1
  | y :: ys => factors y ys ^ 2 * disc ys

def wt (x : ℕ) (xs : List ℕ) := disc xs * factors 0 xs * factors x xs

theorem prepend (x : ℕ) (xs : List ℕ) :
    wt 0 (x::xs) = x^2 * factors 0 xs * factors x xs * wt x xs := by
  have h : factors 0 (x :: xs) = x * factors 0 xs := by
    simp [factors, gap]
  unfold wt
  rw [disc, h]
  ring

theorem gain (x : ℕ) (xs : List ℕ) (hx : 0 < x) :
    wt x xs ≤ wt 0 (x::xs) := by
  rw [prepend]
  by_cases h : factors 0 xs = 0
  · simp [wt, h]
  by_cases k : factors x xs = 0
  · simp [wt, k]
  have p : 1 ≤ x^2 * factors 0 xs * factors x xs := by
    exact Nat.mul_pos (Nat.mul_pos (by positivity) (by omega)) (by omega)
  exact le_trans (le_of_eq (one_mul _).symm) (Nat.mul_le_mul_right _ p)

theorem separate (x : ℕ) (xs : List ℕ) (h : x ∈ xs) : factors x xs = 0 := by
  induction xs with
  | nil => simp at h
  | cons a ys ih =>
    rw [show factors x (a::ys) = gap x a * factors x ys by simp [factors]]
    rcases List.mem_cons.mp h with ha|ha
    · simp [ha, gap]
    · simp [ih ha]

theorem support (xs : List ℕ) (h : 0 < wt 0 xs) : 0 ∉ xs ∧ xs.Nodup := by
  induction xs with
  | nil => simp
  | cons a ys ih =>
    rw [prepend] at h
    have ha : a ≠ 0 := by intro e; simp [e] at h
    have tail : 0 < wt 0 ys := by
      by_contra! no
      simp only [Nat.le_zero] at no
      unfold wt at no
      simp only [Nat.mul_eq_zero] at no
      rcases no with (hh|hh)|hh <;> simp [wt,hh] at h
    have dis : a ∉ ys := by
      intro eq
      simp [wt, separate a ys eq] at h
    exact ⟨by simp [Ne.symm ha, (ih tail).1], List.nodup_cons.mpr ⟨dis,(ih tail).2⟩⟩

-- The list retains repetitions of equal counts at different indices.
def rows (vs : List ℕ) : ℕ → List (List ℕ)
  | 0 => [[]]
  | j+1 => vs.flatMap fun x => (rows vs j).map (List.cons x)

theorem rowShape (vs : List ℕ) (j : ℕ) (xs : List ℕ) (h : xs ∈ rows vs j) :
    xs.length = j ∧ ∀ x ∈ xs, x ∈ vs := by
  induction j generalizing xs with
  | zero => simp [rows] at h; simp [h]
  | succ k ih =>
    rw [rows] at h
    obtain ⟨x,hx,hxs⟩ := List.mem_flatMap.mp h
    obtain ⟨ys,hy,rfl⟩ := List.mem_map.mp hxs
    have p := ih ys hy
    simp [p.1, hx]
    exact p.2

def level (vs : List ℕ) (x j : ℕ) := ((rows vs j).map (wt x)).sum

theorem block (vs : List ℕ) (d x : ℕ) (hx : x ∈ vs) (pos : 0 < x)
    (cap : (vs.toFinset.erase 0).card ≤ d) : level vs x d = 0 := by
  apply List.sum_eq_zero
  intro v hv
  obtain ⟨xs,hs,rfl⟩ := List.mem_map.mp hv
  by_contra ne
  have hp := support (x::xs) (lt_of_lt_of_le (Nat.pos_of_ne_zero ne) (gain x xs pos))
  have sub : (x::xs).toFinset ⊆ vs.toFinset.erase 0 := by
    intro y hy
    have hy' := List.mem_toFinset.mp hy
    refine Finset.mem_erase.mpr ⟨fun e => hp.1 (e ▸ hy'), List.mem_toFinset.mpr ?_⟩
    rcases List.mem_cons.mp hy' with eq|hm
    · exact eq.symm ▸ hx
    · exact (rowShape vs d xs hs).2 y hm
  have bad := le_trans (Finset.card_le_card sub) cap
  rw [List.toFinset_card_of_nodup hp.2,List.length_cons,(rowShape vs d xs hs).1] at bad
  omega

theorem shift (vs : List ℕ) (j x : ℕ) (hx : x ∈ vs) (pos : 0 < x) :
    level vs x j ≤ level vs 0 (j+1) := by
  have take : ∀ a : List ℕ, x ∈ a →
      ((rows vs j).map (fun xs => wt 0 (x::xs))).sum ≤
      ((a.flatMap fun y => (rows vs j).map (List.cons y)).map (wt 0)).sum := by
    intro a
    induction a with
    | nil => simp
    | cons y ys ih =>
      intro h
      rw [List.flatMap_cons, List.map_append, List.sum_append]
      rcases List.mem_cons.mp h with eq|hh
      · subst y
        simp [List.map_map, Function.comp_def]
      · exact le_trans (ih hh) (Nat.le_add_left ..)
  unfold level
  rw [rows]
  apply le_trans _ (take vs hx)
  induction rows vs j with
  | nil => simp
  | cons xs rest ih =>
    simp only [List.map_cons,List.sum_cons]
    exact Nat.add_le_add (gain x xs pos) ih

-- Integer series at K. Zero at one degree is enough to stop the shift.
def series (f : ℕ → ℕ) (K : ℕ) : ℕ → ℕ
  | 0 => f 0
  | d+1 => series f K d + K^(d+1) * f (d+1)

theorem telescope (f g : ℕ → ℕ) (K d : ℕ) (next : ∀ j, f j ≤ g (j+1)) :
    g 0 + K*series f K d ≤ series g K d + K^(d+1)*f d := by
  induction d with
  | zero => simp [series]
  | succ j ih =>
    rw [series,series,mul_add,← add_assoc,← mul_assoc,← pow_succ']
    exact Nat.add_le_add_right (le_trans ih (Nat.add_le_add_left
      (Nat.mul_le_mul_left _ (next j)) _)) _

theorem bound (vs : List ℕ) (K d x : ℕ) (hx : x ∈ vs) (pos : 0 < x)
    (cap : (vs.toFinset.erase 0).card ≤ d) :
    1 + K * series (level vs x) K d ≤ series (level vs 0) K d := by
  have h := telescope (level vs x) (level vs 0) K d (fun j => shift vs j x hx pos)
  rw [block vs d x hx pos cap, mul_zero, add_zero] at h
  have h0 : level vs 0 0 = 1 := by simp [level, rows, wt, disc, factors]
  rwa [h0] at h

-- A linear first variation would have to distinguish each one-coordinate
-- perturbation as well as their sum. Error is strictly below one quarter.
theorem variation (a b u v ε : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (ab : a ≤ b)
    (tol : 4*ε < 1) (yes : u ≤ a + ε*a) (no : v ≤ ε*b)
    (both : (1-ε)*(a+b) ≤ u+v) : a=0 ∧ b=0 := by
  by_contra ne
  have h : 0 < a+b := by
    by_contra! h
    exact ne ⟨by linarith, by linarith⟩
  nlinarith [mul_pos (sub_pos.mpr tol) h]

#print axioms variation
#print axioms prepend
#print axioms gain
#print axioms separate
#print axioms support
#print axioms rowShape
#print axioms block
#print axioms shift
#print axioms telescope
#print axioms bound
end DistinctCounts
