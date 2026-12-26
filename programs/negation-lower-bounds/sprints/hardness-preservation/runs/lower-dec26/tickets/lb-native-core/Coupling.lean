import Std

/- Formula (14) on two equally large finite lists of atoms, sorted by weight.
   The first k atoms on the yes side are paired with the last k on the no
   side. All other pairs gain at least e, and no atom changes its weight. -/
namespace NativeCoupling

def tail (l : List Nat) (t : Nat) := (l.filter (fun x => decide (t ≤ x))).length
def Down (l : List Nat) := l.Pairwise (· ≥ ·)

theorem quantile (l : List Nat) (desc : Down l) (t i : Nat) (hi : i < l.length) :
    t ≤ l[i] ↔ i < tail l t := by
  unfold Down at desc
  induction l generalizing i with
  | nil => simp at hi
  | cons y ys ih =>
    obtain ⟨top, down⟩ := List.pairwise_cons.mp desc
    by_cases h : t ≤ y
    · have cc : tail (y :: ys) t = tail ys t + 1 := by simp [tail, h]
      rw [cc]
      cases i with
      | zero => simp [h]
      | succ j =>
        rw [List.getElem_cons_succ]
        exact (ih down j (by simpa using hi)).trans (Nat.succ_lt_succ_iff).symm
    · have below : ∀ v ∈ y :: ys, v < t := by
        intro v hv
        rcases List.mem_cons.mp hv with eq | hy
        · omega
        · have := top v hy
          omega
      have off : tail (y :: ys) t = 0 := by
        unfold tail
        rw [List.filter_eq_nil_iff.mpr (fun v hv => by
          have := below v hv
          simp only [decide_eq_true_eq]
          omega)]
        rfl
      have := below _ (List.getElem_mem hi)
      omega

theorem appendSum (a b : List Nat) : (a ++ b).sum = a.sum + b.sum := by
  induction a with
  | nil => simp
  | cons x xs ih => simp [ih, Nat.add_assoc]

theorem bound (a : List Nat) (r : Nat) (cap : ∀ x ∈ a, x ≤ r) :
    a.sum ≤ r*a.length := by
  induction a with
  | nil => simp
  | cons x xs ih =>
    have hx := cap x (by simp)
    have hxs := ih (fun v hv => cap v (by simp [hv]))
    rw [List.sum_cons, List.length_cons, Nat.mul_succ]
    omega

theorem pointSum (a b : List Nat) (e : Nat) (eq : a.length = b.length)
    (shift : ∀ i (hi : i < a.length) (hj : i < b.length), a[i]+e ≤ b[i]) :
    a.sum + e*a.length ≤ b.sum := by
  induction a generalizing b with
  | nil => simp
  | cons x xs ih =>
    cases b with
    | nil => simp at eq
    | cons y ys =>
      have head := shift 0 (by simp) (by simp)
      simp only [List.getElem_cons_zero] at head
      have rest := ih ys (by simpa using eq) (fun i hi hj => by
        simpa only [List.getElem_cons_succ] using
          shift (i+1) (by simpa using hi) (by simpa using hj))
      rw [List.sum_cons, List.sum_cons, List.length_cons, Nat.mul_succ]
      omega

-- a and d are the two tails of the rotation, each of k atoms.
theorem rotate (a b c d : List Nat) (e r : Nat)
    (same : a.length = d.length) (len : b.length = c.length)
    (yes : Down (a ++ b)) (no : Down (c ++ d))
    (cap : ∀ x ∈ a ++ b, x ≤ r)
    (tails : ∀ t, 1 ≤ t → t ≤ r+e →
      tail (a ++ b) (t-e) ≤ tail (c ++ d) t + a.length)
    (pos : 1 ≤ e) :
    (c ++ d).Perm (d ++ c) ∧
    (∀ i (hi : i < b.length) (hj : i < c.length), b[i]+e ≤ c[i]) ∧
    (a ++ b).sum + e*b.length ≤ (c ++ d).sum + r*d.length := by
  have shift : ∀ i (hi : i < b.length) (hj : i < c.length), b[i]+e ≤ c[i] := by
    intro i hi hj
    have index : a.length+i < (a ++ b).length := by simp [hi]
    have above := (quantile (a ++ b) yes b[i] _ index).mp (by
      rw [List.getElem_append_right (by omega : a.length ≤ a.length+i)]
      simp [show a.length+i-a.length = i by omega])
    have upper := cap b[i] (List.mem_append.mpr (.inr (List.getElem_mem hi)))
    have transfer := tails (b[i]+e) (by omega) (by omega)
    rw [Nat.add_sub_cancel] at transfer
    have atNo := (quantile (c ++ d) no (b[i]+e) i
      (by rw [List.length_append]; omega)).mpr (by omega)
    rwa [List.getElem_append_left hj] at atNo
  refine ⟨List.perm_append_comm, shift, ?_⟩
  have small := bound a r (fun x hx => cap x (List.mem_append.mpr (.inl hx)))
  have large := pointSum b c e len shift
  rw [appendSum, appendSum, ← same]
  omega

#print axioms quantile
#print axioms rotate

end NativeCoupling
