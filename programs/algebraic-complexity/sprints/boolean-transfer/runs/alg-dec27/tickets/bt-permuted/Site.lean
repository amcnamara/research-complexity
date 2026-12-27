import Std

/-! Local comparison and exact cap isolation for the path test in site.md.
Each pair represents the two calls to one pool. Padding is an equal pair.
The row used by the data bit is separate. -/
namespace PermutedSite

abbrev Pairs := List (Nat × Nat)

def rows : Pairs → List Nat
  | [] => []
  | (x,y) :: s => if x = y then x :: rows s else x :: y :: rows s

def allowed : Pairs → Prop
  | [] => True
  | (x,y) :: s => x ∉ rows s ∧ y ∉ rows s ∧ allowed s

def agree : Pairs → Bool
  | [] => true
  | (x,y) :: s => decide (x = y) && agree s

def misses : Pairs → Nat
  | [] => 0
  | (x,y) :: s => misses s + if x = y then 0 else 1

def both (X : Nat → Bool) : Pairs → Bool
  | [] => true
  | (x,y) :: s => X x && X y && both X s

theorem evalRows (X : Nat → Bool) (s : Pairs) :
    (rows s).all X = both X s := by
  induction s with
  | nil => rfl
  | cons p s ih =>
    obtain ⟨x,y⟩ := p
    by_cases h : x = y
    · subst y
      simp [rows, both, ih]
    · simp [rows, both, ih, h, Bool.and_assoc]

theorem simple (s : Pairs) (h : allowed s) : (rows s).Nodup := by
  induction s with
  | nil => simp [rows]
  | cons p s ih =>
    obtain ⟨x,y⟩ := p
    obtain ⟨hx, hy, hs⟩ := h
    by_cases he : x = y <;> simp [rows, he, hx, hy, ih hs]

theorem size (s : Pairs) : (rows s).length = s.length + misses s := by
  induction s with
  | nil => rfl
  | cons p s ih =>
    obtain ⟨x,y⟩ := p
    by_cases he : x = y <;> simp [rows, he, misses, ih] <;> omega

theorem zero_iff (s : Pairs) : misses s = 0 ↔ agree s = true := by
  induction s with
  | nil => simp [misses, agree]
  | cons p s ih =>
    obtain ⟨x,y⟩ := p
    by_cases he : x = y <;> simp [misses, agree, he, ih]

-- The positive sparse filter on a nonempty squarefree support.
def keep (l : Nat) (support : List Nat) : Bool :=
  decide (1 ≤ support.length ∧ support.length ≤ l)

theorem support (d : Nat) (s : Pairs) (h : allowed s) (hd : d ∉ rows s)
    (X : Nat → Bool) :
    (d :: rows s).Nodup ∧
    (d :: rows s).all X = (X d && both X s) :=
  ⟨List.nodup_cons.mpr ⟨hd, simple s h⟩, by simp [evalRows]⟩

theorem compareRows (d : Nat) (s : Pairs) :
    keep (s.length+1) (d :: rows s) = agree s := by
  apply Bool.eq_iff_iff.mpr
  simp only [keep, decide_eq_true_eq, List.length_cons, size, ← zero_iff]
  omega

-- With at most one genuine pair, the extra term uses s.length+2
-- distinct rows, including the same data row, independently of the indices.
theorem isolate (d l : Nat) (s : Pairs) (h : misses s ≤ 1)
    (extra : List Nat) (hsize : extra.length = s.length+2) :
    (keep l (d :: rows s) ^^ keep l extra) =
      (decide (l = s.length+1) && agree s) := by
  by_cases h0 : misses s = 0
  · have ht := (zero_iff s).mp h0
    simp only [keep, List.length_cons, size, hsize, ht]
    by_cases he : l = s.length+1
    · simp [he, h0]
    · have e : (1 ≤ s.length + misses s + 1 ∧ s.length + misses s + 1 ≤ l) ↔
          (1 ≤ s.length + 2 ∧ s.length + 2 ≤ l) := by omega
      simp only [e, Bool.xor_self, he, decide_false, Bool.false_and]
  · have h1 : misses s = 1 := by omega
    have ha : agree s = false := by
      cases hh : agree s
      · rfl
      · exact False.elim (h0 ((zero_iff s).mpr hh))
    simp [keep, size, h1, hsize, ha]

#print axioms support
#print axioms compareRows
#print axioms isolate
end PermutedSite
