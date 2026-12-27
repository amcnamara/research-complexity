import Return
/- MOTION handback on separate stopping times. -/
namespace LocalReturn
variable {B Q S : Type} [DecidableEq B]
variable (zone : Q → B) (visit : Q → S → Q → S → Prop)

def pairs (b : B) (q : Q) : List Q → List (Q × Q)
  | [] => []
  | r :: rest =>
    if zone q = b then (q,r) :: pairs b r rest else pairs b r rest

inductive Chain : S → List (Q × Q) → S → Prop where
  | nil (s : S) : Chain s [] s
  | cons {s q r t rs u} (move : visit q s r t) (more : Chain t rs u) :
    Chain s ((q,r) :: rs) u

theorem chainCat {s t u : S} {xs ys : List (Q × Q)}
    (a : Chain visit s xs t) (b : Chain visit t ys u) :
    Chain visit s (xs ++ ys) u := by
  induction a with
  | nil => exact b
  | cons step _ ih => exact .cons step (ih b)

theorem supportsChain (b : B) {s t : S} {q : Q} {qs : List Q}
    (run : Chain visit s (pairs zone b q qs) t) : Supports zone visit b s q qs := by
  induction qs generalizing q s with
  | nil => trivial
  | cons r qs ih =>
    rw [pairs] at run
    rw [Supports]
    by_cases h : zone q = b
    · rw [if_pos h] at run ⊢
      cases run with
      | cons f back => exact ⟨_,f,ih back⟩
    · rw [if_neg h] at run ⊢
      exact ih run

/-- Each local stop has its own list length, even if a region is entered
    thousands of times after handoff. The full ports carry the held phase. -/
theorem separateStops {w : B → S} {q : Q} {qs : List Q}
    (data : ∀ b, ∃ first last snap out,
      pairs zone b q qs = first ++ last ∧
      Chain visit (w b) first snap ∧ Chain visit snap last out) :
    Run zone visit w q qs := by
  apply assemble
  intro b
  obtain ⟨xs, ys, t, u, eq, pre, post⟩ := data b
  apply supportsChain zone visit b (t:=u)
  rw [eq]
  exact chainCat visit pre post

/-- Bad sites have already used at least half their list. -/
theorem persistence {s L bad consumed : Nat} (positive : 0 < L)
    (disjoint : consumed ≤ s*L/4) (heavy : bad*L ≤ 2*consumed) :
    2*bad ≤ s := by
  apply Nat.le_of_mul_le_mul_right (c:=L) _ positive
  rw [Nat.mul_assoc]
  omega

theorem markerTail (s L pre : Nat) (small : pre ≤ s*L/8) :
    s*L/8 ≤ s*L/4 - pre := by omega

#print axioms chainCat
#print axioms supportsChain
#print axioms separateStops
#print axioms persistence
#print axioms markerTail
end LocalReturn

/- Supervisor extension. Reverse the post-marker samples so that index i
   counts how many selected moves are still due after the sample. -/
namespace TileArea

theorem outstanding (s L paid live j : Nat) (split : s = paid + live)
    (disjoint : paid * L ≤ j) : s * L - j ≤ live * L := by
  rw [split, Nat.add_mul]
  omega

private theorem extendSum (xs : List Nat) (k : Nat) :
    (xs ++ [k]).sum = xs.sum + k := by
  induction xs with
  | nil => simp
  | cons y ys ih => simp [ih, Nat.add_assoc]

private theorem triangle (n : Nat) :
    2 * (List.range n).sum = n * (n - 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, extendSum, Nat.mul_add, ih]
    cases n with
    | zero => simp
    | succ k =>
      simp only [Nat.add_sub_cancel, Nat.succ_sub_one]
      simp only [Nat.succ_mul, Nat.mul_succ]
      omega

/-- p / q is the per-move lower rate, e.g. delta / L. -/
theorem tailArea (n p q : Nat) (sample : Nat → Nat)
    (bound : ∀ i < n, p * i ≤ q * sample i) :
    p * (n * (n - 1)) ≤ 2 * (q * ((List.range n).map sample).sum) := by
  have sumBound : ∀ ys : List Nat, (∀ i ∈ ys, i < n) →
      p * ys.sum ≤ q * (ys.map sample).sum := by
    intro ys
    induction ys with
    | nil => simp
    | cons i ys ih =>
      intro h
      simp only [List.sum_cons, List.map_cons, Nat.mul_add]
      exact Nat.add_le_add (bound i (h i (by simp))) (ih (fun j hj => h j (by simp [hj])))
  rw [← triangle, Nat.mul_left_comm p 2]
  exact Nat.mul_le_mul_left 2 (sumBound _ (fun _ hi => List.mem_range.mp hi))

#print axioms outstanding
#print axioms tailArea
end TileArea
