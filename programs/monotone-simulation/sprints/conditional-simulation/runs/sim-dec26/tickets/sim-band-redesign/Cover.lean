import Std

namespace ProgramCover

/- Follow a largest subtree at each level. The entries are the numbers
   of available next blocks and the numbers of completions. -/
theorem fattest (xs : List Nat) (live : xs ≠ []) :
    ∃ x ∈ xs, xs.sum ≤ xs.length*x := by
  have choose (a : Nat) (as : List Nat) :
      ∃ x ∈ a::as, ∀ y ∈ a::as, y ≤ x := by
    induction as generalizing a with
    | nil => exact ⟨a, by simp, by simp⟩
    | cons b bs ih =>
      obtain ⟨x,hx,top⟩ := ih b
      by_cases h : a ≤ x
      · refine ⟨x, List.mem_cons_of_mem _ hx, ?_⟩
        intro z hz
        rcases List.mem_cons.mp hz with rfl | t
        · exact h
        · exact top z t
      · refine ⟨a, by simp, ?_⟩
        intro z hz
        rcases List.mem_cons.mp hz with rfl | t
        · exact Nat.le_refl _
        · exact Nat.le_trans (top z t) (by omega)
  have upper (x : Nat) (as : List Nat) (ub : ∀ y ∈ as, y ≤ x) :
      as.sum ≤ as.length*x := by
    induction as with
    | nil => simp
    | cons a as ih =>
      have f := ih (fun y h => ub y (List.mem_cons_of_mem a h))
      have g := ub a (by simp)
      simp only [List.sum_cons,List.length_cons,Nat.succ_mul]
      omega
  cases xs with
  | nil => contradiction
  | cons a as =>
    obtain ⟨x,hx,top⟩ := choose a as
    exact ⟨x,hx,upper _ _ top⟩

def pathBound : Nat → List Nat → Prop
  | n, [] => n ≤ 1
  | n, d::ds => ∃ m, n ≤ d*m ∧ pathBound m ds

def mulList : List Nat → Nat
  | [] => 1
  | d::ds => d * mulList ds

theorem density (n : Nat) (ds : List Nat) (ok : pathBound n ds) :
    n ≤ mulList ds := by
  induction ds generalizing n with
  | nil => exact ok
  | cons d ds ih =>
    obtain ⟨m,hm,k⟩ := ok
    exact Nat.le_trans hm (Nat.mul_le_mul_left d (ih m k))

/- Guarded vote gap and a possibly different residual at the two ends. -/
theorem gain (Ay An Ey En y n s a b : Nat)
    (yes : Ey+1 ≤ Ay) (no : An ≤ En)
    (gap : Ay ≤ An+a) (extra : y ≤ n+b)
    (price : a+b ≤ s) : (Ey+y)+1 ≤ (En+n)+s := by omega

def sweep (f : Nat → Nat) (l : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => sweep f l k + (f (k+l) - f k)

theorem oneMore (f : Nat → Nat) (mono : ∀ i j, i ≤ j → f i ≤ f j)
    (k l : Nat) : sweep f (l+1) k = sweep f l k + (f (k+l) - f l) := by
  induction k with
  | zero => simp [sweep]
  | succ k ih =>
    simp only [sweep, ih, show k+(l+1)=k+1+l by omega]
    have p := mono k (k+l) (by omega)
    have q := mono (k+l) (k+1+l) (by omega)
    have t := mono l (k+l) (by omega)
    omega

theorem slide (f : Nat → Nat) (mono : ∀ i j, i ≤ j → f i ≤ f j)
    (k l D : Nat) (width : ∀ i j, f i ≤ f j + D) :
    sweep f l k ≤ l*D := by
  induction l with
  | zero =>
    have base (m : Nat) : sweep f 0 m = 0 := by
      induction m with
      | zero => rfl
      | succ m ih => simp [sweep, ih]
    simp [base]
  | succ l ih =>
    rw [oneMore _ mono,Nat.succ_mul]
    have p := width (k+l) l
    omega

#print axioms fattest
#print axioms density
#print axioms gain
#print axioms slide
end ProgramCover
