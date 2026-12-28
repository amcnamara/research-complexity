import Mathlib.Data.List.Perm.Basic
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Ring

/-!
For a list of fibre sizes, pick counts unordered sets on which the map
is injective. Integer scaling makes the mean integral even if the number
of bins does not divide the number of labels.
-/
namespace MapLoss

def pick : List ℕ → ℕ → ℕ
  | _, 0 => 1
  | [], _ + 1 => 0
  | x :: l, k + 1 => pick l (k+1) + x * pick l k

theorem reorder {l r : List ℕ} (h : l.Perm r) (k : ℕ) : pick l k = pick r k := by
  induction h generalizing k with
  | nil => rfl
  | cons x _ ih =>
    cases k with
    | zero => rfl
    | succ k => rw [pick, pick, ih (k+1), ih k]
  | swap x y l =>
    match k with
    | 0 => rfl
    | 1 => simp only [pick]; ring
    | k + 2 => simp only [pick]; ring
  | trans _ _ ih jh => exact (ih k).trans (jh k)

/-- Move the excess above the mean from one bin into a lower bin. -/
theorem smooth (u y a : ℕ) (hy : y ≤ a) (l : List ℕ) (k : ℕ) :
    pick ((a+u) :: y :: l) k ≤ pick (a :: (y+u) :: l) k := by
  match k with
  | 0 => exact le_rfl
  | 1 => simp only [pick]; exact le_of_eq (by ring)
  | k + 2 =>
    simp only [pick]
    have h := Nat.mul_le_mul_right (u * pick l k) hy
    generalize pick l k = c at *
    generalize pick l (k+1) = b
    generalize pick l (k+2) = d
    calc
      _ = d + (a+y+u)*b + a*y*c + y*(u*c) := by ring
      _ ≤ d + (a+y+u)*b + a*y*c + a*(u*c) := Nat.add_le_add_left h _
      _ = _ := by ring

private theorem lower (l : List ℕ) (a : ℕ) (h : l.length * a < l.sum) :
    ∃ x ∈ l, a < x := by
  induction l with
  | nil => simp at h
  | cons x l ih =>
    rw [List.length_cons, Nat.add_mul, one_mul, List.sum_cons] at h
    by_cases hx : a < x
    · exact ⟨x, by simp, hx⟩
    obtain ⟨y, hy, hya⟩ := ih (by omega)
    exact ⟨y, by simp [hy], hya⟩

private theorem upper (l : List ℕ) (a : ℕ) (h : l.sum < l.length * a) :
    ∃ x ∈ l, x < a := by
  induction l with
  | nil => simp at h
  | cons x l ih =>
    rw [List.length_cons, Nat.add_mul, one_mul, List.sum_cons] at h
    by_cases hx : x < a
    · exact ⟨x, by simp, hx⟩
    obtain ⟨y, hy, hya⟩ := ih (by omega)
    exact ⟨y, by simp [hy], hya⟩

private theorem balance (a n : ℕ) (l : List ℕ) (len : l.length = n)
    (tot : l.sum = n*a) (k : ℕ) : pick l k ≤ n.choose k * a^k := by
  induction n generalizing l k with
  | zero =>
    have e : l = [] := List.length_eq_zero_iff.mp len
    cases k <;> simp [e, pick]
  | succ n ih =>
    have first : ∃ x ∈ l, a ≤ x := by
      cases l with
      | nil => simp at len
      | cons y l =>
        by_cases hy : a ≤ y
        · exact ⟨y, by simp, hy⟩
        rw [List.sum_cons, Nat.succ_mul] at tot
        rw [List.length_cons] at len
        obtain ⟨x, hx, ha⟩ := lower l a (by rw [show l.length = n by omega]; omega)
        exact ⟨x, by simp [hx], ha.le⟩
    obtain ⟨x, hx, hax⟩ := first
    have perm := List.perm_cons_erase hx
    rw [reorder perm]
    rw [perm.length_eq, List.length_cons] at len
    rw [perm.sum_eq, List.sum_cons, Nat.succ_mul] at tot
    have split : ∃ r : List ℕ, r.length = n ∧ r.sum = n*a ∧
        pick ((a+(x-a)) :: l.erase x) k ≤ pick (a :: r) k := by
      by_cases eq : x = a
      · refine ⟨l.erase x, by omega, by omega, ?_⟩
        rw [show x-a = 0 by omega, Nat.add_zero]
      obtain ⟨y, hy, hya⟩ := upper (l.erase x) a (by
        rw [show (l.erase x).length = n by omega]; omega)
      have rest := List.perm_cons_erase hy
      rw [rest.length_eq, List.length_cons] at len
      rw [rest.sum_eq, List.sum_cons] at tot
      refine ⟨(y+(x-a)) :: (l.erase x).erase y, ?_, ?_, ?_⟩
      · rw [List.length_cons]; omega
      · rw [List.sum_cons]; omega
      · rw [reorder (rest.cons _)]
        exact smooth _ _ _ hya.le _ _
    obtain ⟨r, hr, hs, h⟩ := split
    rw [show a+(x-a) = x by omega] at h
    apply h.trans
    cases k with
    | zero => simp [pick]
    | succ k =>
      rw [pick, Nat.choose_succ_succ, pow_succ]
      apply (Nat.add_le_add (ih r hr hs (k+1)) (Nat.mul_le_mul_left a (ih r hr hs k))).trans
      rw [pow_succ]
      exact le_of_eq (by ring)

private theorem scale (l : List ℕ) (b k : ℕ) :
    pick (l.map (b * ·)) k = b^k * pick l k := by
  induction l generalizing k with
  | nil => cases k <;> simp [pick]
  | cons x l ih =>
    cases k with
    | zero => simp [pick]
    | succ k => rw [List.map_cons, pick, pick, ih, ih, pow_succ]; ring

theorem arbitraryLoads (l : List ℕ) (k : ℕ) :
    l.length^k * pick l k ≤ l.length.choose k * l.sum^k := by
  rw [← scale]
  apply balance
  · exact List.length_map _
  generalize l.length = b
  induction l with
  | nil => simp
  | cons x l ih => simp [ih, mul_add]

/-- Each list is the vector of bin sizes for one seed. -/
def mass (maps : List (List ℕ)) (m : ℕ) := (maps.map (fun l => pick l m)).sum

private theorem boundMass (B N m : ℕ) (maps : List (List ℕ))
    (same : ∀ l ∈ maps, l.length = B ∧ l.sum = N) :
    B^m * mass maps m ≤ maps.length * (B.choose m * N^m) := by
  induction maps with
  | nil => simp [mass]
  | cons l maps ih =>
    obtain ⟨hb, hn⟩ := same l (by simp)
    have first := arbitraryLoads l m
    rw [hb, hn] at first
    have tail := ih (fun r hr => same r (List.mem_cons_of_mem _ hr))
    change B^m * (pick l m + mass maps m) ≤ _
    rw [List.length_cons, Nat.succ_mul, Nat.mul_add, Nat.add_comm _ (B.choose m * N^m)]
    exact Nat.add_le_add first tail

/-- The cover premise counts extensions of injective m-subsets to d-subsets.
The right side now depends only on the dimensions. -/
theorem coverage (B N d m : ℕ) (maps : List (List ℕ))
    (same : ∀ l ∈ maps, l.length = B ∧ l.sum = N)
    (cover : N.choose d ≤ mass maps m * (N-m).choose (d-m)) :
    B^m * N.choose d ≤ maps.length * (B.choose m * N^m) * (N-m).choose (d-m) := by
  apply (Nat.mul_le_mul_left (B^m) cover).trans
  rw [← mul_assoc]
  exact Nat.mul_le_mul_right _ (boundMass _ _ _ _ same)

#print axioms coverage

#print axioms reorder
#print axioms smooth
#print axioms arbitraryLoads

end MapLoss
