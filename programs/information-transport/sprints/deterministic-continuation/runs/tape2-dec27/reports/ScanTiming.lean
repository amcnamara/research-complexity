import Pins

/- Counting and edge accounting only. The input law and the stopped
   single-cut replay bounds are hypotheses of the application. -/
namespace ScanTiming

open Pins

variable {α : Type}

private theorem joinCount (bad : α → Bool) (xs ys : List α) :
    count bad (xs ++ ys) = count bad xs + count bad ys := by
  induction xs with
  | nil => simp [count]
  | cons x xs ih => simp [count, ih, Nat.add_assoc]

private theorem perStem (bad : α → Bool) (groups : List (List α)) (cap : Nat)
    (bound : ∀ xs ∈ groups, count bad xs ≤ cap) :
    count bad groups.flatten ≤ groups.length * cap := by
  induction groups with
  | nil => simp [count]
  | cons xs groups ih =>
    have hx := bound xs (by simp)
    have hg := ih (fun ys h => bound ys (by simp [h]))
    rw [List.flatten_cons, joinCount, List.length_cons, Nat.succ_mul]
    omega

/-- Each cut partitions the same ordered row list into consecutive stems.
    A row marked at any cut can be charged once, even for adaptive selection. -/
theorem simultaneous (rows : List α) (cuts : List Nat)
    (stems : Nat → List (List α)) (miss : Nat → α → Bool) (cap : Nat → Nat)
    (partition : ∀ r ∈ cuts, (stems r).flatten = rows)
    (bound : ∀ r ∈ cuts, ∀ xs ∈ stems r, count (miss r) xs ≤ cap r) :
    count (fun x => cuts.any (fun r => miss r x)) rows ≤
      (cuts.map (fun r => (stems r).length * cap r)).sum := by
  apply adaptive rows cuts miss (fun r => (stems r).length * cap r)
  intro r hr
  rw [← partition r hr]
  exact perStem (miss r) (stems r) (cap r) (bound r hr)

theorem remaining (m h j : Nat) (start : (m + 15) / 16 ≤ h)
    (first : j ≤ h - h / 8) :
    m / 128 ≤ h / 8 ∧ h / 8 ≤ h - j := by
  omega

/-- Closed site intervals [l,r] and [s,t] inside [a,b].
    An interval with q sites has q-1 internal edges. -/
theorem original (a l r b s t : Nat) (al : a ≤ l) (lr : l ≤ r) (rb : r ≤ b)
    (u : a ≤ s) (v : s ≤ t) (w : t ≤ b) :
    (t - s) - ((b - a) - (r - l)) ≤ min r t - max l s := by
  omega

/-- The initial guarantee may already have been discharged before release. -/
theorem outstanding (owed early later : List Int)
    (paid : ∀ e ∈ owed, e ∈ early ++ later) :
    ∀ e ∈ owed, e ∉ early → e ∈ later := by
  intro e he h
  exact (List.mem_append.mp (paid e he)).resolve_left h

/-- Project the rejecting walk to the closed interval of the initial bill
    and translate its left endpoint to zero. Absolute variation then counts
    exactly the traversals of edges of that interval. -/
def dist (x y : Nat) := (x - y) + (y - x)

def travel (x : Nat) : List Nat → Nat
  | [] => 0
  | y :: ys => dist x y + travel y ys

private theorem reach (x z : Nat) (xs : List Nat) (seen : z ∈ xs) :
    dist x z ≤ travel x xs := by
  induction xs generalizing x with
  | nil => simp at seen
  | cons y ys ih =>
    rw [travel]
    rcases List.mem_cons.mp seen with eq | inside
    · subst z
      omega
    · have h := ih y inside
      unfold dist at *
      omega

theorem bothEnds (x l r : Nat) (xs : List Nat)
    (left : l ∈ xs) (right : r ∈ xs) :
    dist l r + min (dist x l) (dist x r) ≤ travel x xs := by
  induction xs generalizing x with
  | nil => simp at left
  | cons y ys ih =>
    rw [travel]
    rcases List.mem_cons.mp left with yl | hl
    · subst l
      rcases List.mem_cons.mp right with yr | hr
      · subst r
        unfold dist
        omega
      · have h := reach y r ys hr
        omega
    · rcases List.mem_cons.mp right with yr | hr
      · subst r
        have h := reach y l ys hl
        unfold dist at *
        omega
      · have h := ih y hl hr
        unfold dist at *
        omega

#print axioms bothEnds
#print axioms simultaneous
#print axioms remaining
#print axioms original
#print axioms outstanding
end ScanTiming
