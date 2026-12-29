import Std

/- A clipped integer extension on the square lattice. The proof treats an
   arbitrary finite list of prescribed heights. The check of which port
   words supply consistent data is separate. -/
namespace SimplexFilling

abbrev Pt := Int × Int
abbrev Entry := Pt × Int

def dist (p q : Pt) : Int :=
  max (max (p.1 - q.1) (q.1 - p.1)) (max (p.2 - q.2) (q.2 - p.2))

def height (cap : Int) (p : Pt) : List Entry → Int
  | [] => cap
  | (q, h) :: xs => min (h + dist p q) (height cap p xs)

theorem below (cap : Int) (p : Pt) (xs : List Entry) (v : Int)
    (hc : v ≤ cap) (hcns : ∀ e ∈ xs, v ≤ e.2 + dist p e.1) :
    v ≤ height cap p xs := by
  induction xs with
  | nil => exact hc
  | cons e xs ih =>
    rcases e with ⟨q, h⟩
    have a : v ≤ h + dist p q := hcns (q,h) (by simp)
    have b := ih (fun e he => hcns e (by simp [he]))
    exact Int.le_min.mpr ⟨a, b⟩

theorem above (cap : Int) (p : Pt) (xs : List Entry) (v : Int)
    (hv : (p, v) ∈ xs) : height cap p xs ≤ v := by
  induction xs with
  | nil => simp at hv
  | cons e xs ih =>
    rcases e with ⟨q, h⟩
    simp only [List.mem_cons] at hv
    simp only [height]
    rcases hv with eq | mem
    · cases eq
      simp only [dist, Int.sub_self, Int.max_self, Int.add_zero]
      exact Int.min_le_left ..
    · exact Int.le_trans (Int.min_le_right ..) (ih mem)

theorem extends_data (cap : Int) (p : Pt) (xs : List Entry) (v : Int)
    (hv : (p, v) ∈ xs) (hc : v ≤ cap)
    (hcns : ∀ e ∈ xs, v ≤ e.2 + dist p e.1) :
    height cap p xs = v :=
  Int.le_antisymm (above cap p xs v hv) (below cap p xs v hc hcns)

private theorem max_step {a b c d : Int} (ha : a ≤ c + 1) (hb : b ≤ d + 1) :
    max a b ≤ max c d + 1 :=
  Int.max_le.mpr ⟨Int.le_trans ha (Int.add_le_add_right (Int.le_max_left ..) _),
    Int.le_trans hb (Int.add_le_add_right (Int.le_max_right ..) _)⟩

private theorem min_step {a b c d : Int} (ha : a ≤ c + 1) (hb : b ≤ d + 1) :
    min a b ≤ min c d + 1 := by
  rw [Int.min_def c d]
  split
  · exact Int.le_trans (Int.min_le_left ..) ha
  · exact Int.le_trans (Int.min_le_right ..) hb

theorem step (cap : Int) (p q : Pt) (xs : List Entry) (hpq : dist p q ≤ 1) :
    height cap p xs ≤ height cap q xs + 1 ∧
    height cap q xs ≤ height cap p xs + 1 := by
  induction xs with
  | nil => simp only [height]; omega
  | cons e xs ih =>
    rcases e with ⟨r, h⟩
    have dd : dist p r ≤ dist q r + 1 ∧ dist q r ≤ dist p r + 1 := by
      simp only [dist, Int.max_le] at hpq
      unfold dist
      constructor <;> apply max_step <;> apply max_step <;> omega
    simp only [height]
    exact ⟨min_step (by omega) ih.1, min_step (by omega) ih.2⟩

def Full (a b c : Int) : Prop := a ≠ b ∧ b ≠ c ∧ c ≠ a

theorem no_full (cap : Int) (xs : List Entry) (p q r : Pt)
    (hpq : dist p q ≤ 1) (hqr : dist q r ≤ 1) (hrp : dist r p ≤ 1) :
    ¬ Full (height cap p xs % 3) (height cap q xs % 3) (height cap r xs % 3) := by
  have a := step cap p q xs hpq
  have b := step cap q r xs hqr
  have c := step cap r p xs hrp
  have clash : height cap p xs = height cap q xs ∨
      height cap q xs = height cap r xs ∨ height cap r xs = height cap p xs := by omega
  rcases clash with e | e | e <;> simp [Full, e]

-- In a single-port square rotate the corners so the marked edge comes first.
-- Each choice of diagonal has exactly one nonzero triangle of the stated sign.
def sign (a b c : Int) : Int :=
  if a = b ∨ b = c ∨ c = a then 0 else if (b - a) % 3 = 1 then 1 else -1

theorem port (s : Int) (hs : s = 1 ∨ s = -1) :
    let a := s % 3
    let b := (2*s) % 3
    (sign a b 0, sign 0 0 b) = (s, 0) ∧ (sign a b 0, sign a 0 0) = (s, 0) := by
  rcases hs with rfl | rfl <;> decide

#print axioms extends_data
#print axioms no_full
#print axioms port

end SimplexFilling
