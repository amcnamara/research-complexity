import Std

/- The list has one entry per answer, preserving multiplicities.
   Integer conservation is a hypothesis in the counting theorems. -/
namespace RelativeBoundary

inductive Kind where
  | lp | lm | rp | rm
  deriving DecidableEq
open Kind

def vote : Kind → Bool
  | lp | rm => false
  | rp | lm => true

def rightDegree (w : List Kind) : Int := (w.count rp : Int) - w.count rm
def total (w : List Kind) : Int := rightDegree w + w.count lp - w.count lm
def bit (w : List Kind) := decide (0 < rightDegree w)

def noCancellation (w : List Kind) : Prop :=
  (lp ∉ w ∨ lm ∉ w) ∧ (rp ∉ w ∨ rm ∉ w)

def errors (w : List Kind) (b : Bool) : Nat :=
  (w.filter (fun a => vote a != b)).length

theorem votes (w : List Kind) :
    errors w false = w.count rp + w.count lm ∧
    errors w true = w.count lp + w.count rm ∧
    w.length = errors w false + errors w true := by
  unfold errors
  induction w with
  | nil => decide
  | cons a w ih =>
    cases a <;> simp [vote, List.count_cons] at ih ⊢ <;> omega

theorem margin (w : List Kind) (h : total w = 1) :
    (errors w false : Int) - errors w true = 2 * rightDegree w - 1 := by
  have hv := votes w
  unfold total rightDegree at h
  unfold rightDegree
  omega

theorem exact_error (w : List Kind) (h : total w = 1) :
    2 * errors w (bit w) + (2 * rightDegree w - 1).natAbs = w.length := by
  have hm := margin w h
  have hv := (votes w).2.2
  unfold bit
  by_cases hd : 0 < rightDegree w
  · rw [decide_eq_true hd]
    omega
  · rw [decide_eq_false hd]
    omega

theorem unanimous_iff (w : List Kind) (h : total w = 1) :
    (∀ a ∈ w, vote a = bit w) ↔ noCancellation w := by
  have hu : (∀ a ∈ w, vote a = bit w) ↔
      ((lp ∈ w → false = bit w) ∧ (lm ∈ w → true = bit w) ∧
       (rp ∈ w → true = bit w) ∧ (rm ∈ w → false = bit w)) := by
    constructor
    · intro f
      exact ⟨f lp, f lm, f rp, f rm⟩
    · rintro ⟨a, b, c, d⟩ k
      cases k
      · exact a
      · exact b
      · exact c
      · exact d
  rw [hu]
  unfold total rightDegree at h
  unfold bit
  by_cases hd : 0 < rightDegree w
  · rw [decide_eq_true hd]
    unfold rightDegree at hd
    simp [noCancellation, ← List.count_pos_iff]
    omega
  · rw [decide_eq_false hd]
    unfold rightDegree at hd
    simp [noCancellation, ← List.count_pos_iff]
    omega

theorem add_pair (w : List Kind) :
    rightDegree (rm :: rp :: w) = rightDegree w ∧
    total (rm :: rp :: w) = total w ∧
    errors (rm :: rp :: w) (bit (rm :: rp :: w)) = errors w (bit w) + 1 := by
  have deg : rightDegree (rm :: rp :: w) = rightDegree w := by
    simp [rightDegree, List.count_cons]
    <;> omega
  refine ⟨deg, ?_, ?_⟩
  · simp [total, deg, List.count_cons]
  · unfold bit
    rw [deg]
    cases decide (0 < rightDegree w) <;> simp [errors, vote]

#print axioms margin
#print axioms exact_error
#print axioms unanimous_iff
#print axioms add_pair

end RelativeBoundary

namespace RelativeBoundary

open Kind

inductive Label where | zero | one | two
open Label

abbrev Edge := Label × Label
abbrev Triangle := Label × Label × Label

def weight : Edge → Int
  | (zero, one) => 1
  | (one, zero) => -1
  | _ => 0

def boundary : Triangle → List Edge
  | (a, b, c) => [(a, b), (b, c), (c, a)]

def flux : List Edge → Int
  | [] => 0
  | e :: tail => weight e + flux tail

def full (r : Bool) : Triangle → List Kind
  | (zero, one, two) | (one, two, zero) | (two, zero, one) =>
    [if r then rp else lp]
  | (one, zero, two) | (zero, two, one) | (two, one, zero) =>
    [if r then rm else lm]
  | _ => []

theorem face (r : Bool) (t : Triangle) :
    total (full r t) = flux (boundary t) ∧
    rightDegree (full r t) = if r then flux (boundary t) else 0 := by
  obtain ⟨x, y, z⟩ := t
  cases x <;> cases y <;> cases z <;> cases r <;> decide

private theorem flux_append (a b : List Edge) : flux (a ++ b) = flux a + flux b := by
  induction a with
  | nil => simp [flux]
  | cons e a ih => simp [flux, ih, Int.add_assoc]

private theorem flux_swap (a : List Edge) : flux (a.map Prod.swap) = -flux a := by
  induction a with
  | nil => decide
  | cons e a ih =>
    have hw : weight e.swap = -weight e := by
      obtain ⟨x, y⟩ := e
      cases x <;> cases y <;> decide
    simp only [List.map_cons, flux, hw, ih]
    omega

private theorem flux_perm {a b : List Edge} (h : a.Perm b) : flux a = flux b := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp only [flux, ih]
  | swap => simp only [flux]; omega
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

/-- Incidences in a region consist of boundary edges plus reversed pairs. -/
def Paired (ts : List Triangle) (ext : List Edge) : Prop :=
  ∃ inner : List Edge, (ts.flatMap boundary).Perm (ext ++ inner ++ inner.map Prod.swap)

private theorem add (a b : List Kind) :
    total (a ++ b) = total a + total b ∧
    rightDegree (a ++ b) = rightDegree a + rightDegree b := by
  simp only [total, rightDegree, List.count_append]
  omega

theorem region (r : Bool) (ts : List Triangle) (ext : List Edge) (h : Paired ts ext) :
    total (ts.flatMap (full r)) = flux ext ∧
    rightDegree (ts.flatMap (full r)) = if r then flux ext else 0 := by
  obtain ⟨pairs, hp⟩ := h
  have hf := flux_perm hp
  rw [flux_append, flux_append, flux_swap] at hf
  have he : flux ext = flux (ts.flatMap boundary) := by omega
  rw [he]
  clear hp hf he
  induction ts with
  | nil => cases r <;> decide
  | cons t ts ih =>
    simp only [List.flatMap_cons, (add _ _).1, (add _ _).2, flux_append,
      (face r t).1, (face r t).2, ih.1, ih.2]
    cases r <;> simp

/-- Shared seam edges may run in either direction. Only the outer flux is fixed. -/
theorem two_regions (l r : List Triangle) (left right seam : List Edge)
    (hl : Paired l (left ++ seam)) (hr : Paired r (right ++ seam.map Prod.swap))
    (ho : flux left + flux right = 1) :
    let w := l.flatMap (full false) ++ r.flatMap (full true)
    total w = 1 ∧ rightDegree w = flux right - flux seam := by
  have a := region false l _ hl
  have b := region true r _ hr
  simp only [flux_append, flux_swap, Bool.false_eq_true, if_false, if_true] at a b
  dsimp only
  rw [(add _ _).1, (add _ _).2]
  omega

#print axioms face
#print axioms region
#print axioms two_regions

end RelativeBoundary
