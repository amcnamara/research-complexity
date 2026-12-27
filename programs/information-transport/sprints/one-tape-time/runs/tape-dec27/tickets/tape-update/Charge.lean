import Std

namespace RowCharge

/-- After a round starts, later motion can be reused in every radius test.
    Only the sums of motion *during* distinct rounds must be disjoint. -/
structure Round where
  moves : Nat
  laterCrossings : List Nat
  hit : Bool

def misses (rs : List Round) := (rs.filter fun r => !r.hit).length

private theorem lowCut (l : List Nat) (k : Nat) (h : l.sum < l.length * k) :
    ∃ x ∈ l, x ≤ k := by
  induction l with
  | nil => simp at h
  | cons a l ih =>
    by_cases ok : a ≤ k
    · exact ⟨a, List.mem_cons_self, ok⟩
    · simp only [List.sum_cons, List.length_cons, Nat.succ_mul] at h
      obtain ⟨x, hx, hle⟩ := ih (by omega)
      exact ⟨x, List.mem_cons_of_mem _ hx, hle⟩

private theorem addDisjoint (rs : List Round) (w : Nat)
    (paid : ∀ r ∈ rs, r.hit = false → w ≤ r.moves) :
    misses rs * w ≤ (rs.map Round.moves).sum := by
  induction rs with
  | nil => simp [misses]
  | cons r rs ih =>
    have tail := ih (fun a ha => paid a (List.mem_cons_of_mem _ ha))
    have head := paid r List.mem_cons_self
    cases h : r.hit <;>
      simp [misses, List.filter_cons, h, Nat.succ_mul] at * <;> omega

/-- The score is paid even when a crossing after the final input symbol
    belongs to the later records of many overlapping rounds. -/
theorem scorePaid (rs : List Round) (w total : Nat)
    (disjoint : (rs.map Round.moves).sum ≤ total)
    (width : ∀ r ∈ rs, r.laterCrossings.length = w)
    (unitMove : ∀ r ∈ rs, r.laterCrossings.sum ≤ total)
    (listed : ∀ r ∈ rs, r.moves < w →
        (∃ x ∈ r.laterCrossings, x ≤ rs.length) → r.hit = true) :
    misses rs * w ≤ total := by
  by_cases big : rs.length * w ≤ total
  · exact Nat.le_trans (Nat.mul_le_mul_right w (List.length_filter_le (fun r => !r.hit) rs)) big
  apply Nat.le_trans _ disjoint
  apply addDisjoint
  intro r hr miss
  have hlt : r.laterCrossings.sum < r.laterCrossings.length * rs.length := by
    rw [width r hr, Nat.mul_comm]
    exact Nat.lt_of_le_of_lt (unitMove r hr) (Nat.lt_of_not_ge big)
  by_cases short : r.moves < w
  · have := listed r hr short (lowCut _ _ hlt)
    simp [miss] at this
  · exact Nat.le_of_not_lt short

variable {I : Type}

/-- A finite tree of independent uniform choices. The list of hits may
    depend on all previous choices, recorded newest first. -/
def counts (choices : List I) (hit : List I → I → Bool) (past : List I) :
    Nat → List Nat
  | 0 => [0]
  | n+1 => choices.flatMap fun j =>
    (counts choices hit (j :: past) n).map (fun b => (hit past j).toNat + b)

private theorem scaleSum {A : Type} (l : List A) (f : A → Nat) (k : Nat) :
    (l.map fun a => k * f a).sum = k * (l.map f).sum := by
  induction l <;> simp_all [Nat.mul_add]

private theorem sumBudget {A : Type} (l : List A) (f g : A → Nat)
    (h : ∀ x ∈ l, f x ≤ g x) : (l.map f).sum ≤ (l.map g).sum := by
  induction l with
  | nil => simp
  | cons x l ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (h x List.mem_cons_self)
      (ih (fun y hy => h y (List.mem_cons_of_mem _ hy)))

private theorem appendSum (l m : List Nat) : (l ++ m).sum = l.sum + m.sum := by
  induction l <;> simp_all [Nat.add_assoc]

private theorem sumOverBranches (choices : List I) (f : I → List Nat) :
    ((choices.flatMap f).map (fun h => 3^h)).sum =
      (choices.map fun j => ((f j).map fun h => 3^h).sum).sum := by
  induction choices <;> simp_all [appendSum]

private theorem constSum (l : List I) (x : Nat) :
    (l.map fun _ => x).sum = l.length * x := by
  induction l <;> simp_all [Nat.succ_mul, Nat.add_comm]

theorem sampleCount (choices : List I) (hit : List I → I → Bool)
    (past : List I) (n : Nat) :
    (counts choices hit past n).length = choices.length ^ n := by
  induction n generalizing past with
  | zero => simp [counts]
  | succ n ih =>
    simp [counts, List.length_flatMap, Function.comp_def, ih, Nat.pow_succ,
      Nat.mul_comm, constSum]

private theorem countPower (l : List I) (f : I → Bool) :
    (l.map fun j => 3 ^ (f j).toNat).sum = l.length + 2 * (l.filter f).length := by
  induction l with
  | nil => rfl
  | cons j l ih =>
    cases eq : f j <;> simp [eq, List.filter_cons, ih] <;> omega

private theorem nextPower (l : List Nat) (b : Nat) :
    ((l.map fun h => b + h).map fun h => 3 ^ h).sum =
      3^b * (l.map fun h => 3 ^ h).sum := by
  simp only [List.map_map, Function.comp_def, Nat.pow_add]
  exact scaleSum l (fun h => 3^h) _

/-- A list is selected before the current index is revealed. No
    independence between the different hit indicators is assumed. -/
theorem moment (choices : List I) (hit : List I → I → Bool)
    (rare : ∀ p, 4 * (choices.filter (hit p)).length ≤ choices.length)
    (past : List I) (n : Nat) :
    2^n * ((counts choices hit past n).map fun h => 3^h).sum ≤
      (3 * choices.length)^n := by
  induction n generalizing past with
  | zero => simp [counts]
  | succ n ih =>
    let child := fun j =>
      ((counts choices hit (j :: past) n).map fun h => 3^h).sum
    let factor := fun j => 3 ^ (hit past j).toNat
    let bound := (3 * choices.length)^n
    have one : 2 * (choices.map factor).sum ≤ 3 * choices.length := by
      unfold factor
      rw [countPower]
      have := rare past
      omega
    have per : ∀ j ∈ choices, 2^n * (factor j * child j) ≤ bound * factor j := by
      intro j _
      rw [Nat.mul_comm (factor j), ← Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ (ih (j :: past))
    rw [counts, sumOverBranches]
    simp only [nextPower]
    change 2^(n+1) * (choices.map fun j => factor j * child j).sum ≤ _
    rw [Nat.pow_succ, Nat.mul_comm _ 2, Nat.mul_assoc, ← scaleSum]
    apply Nat.le_trans (Nat.mul_le_mul_left 2 (sumBudget choices _ _ per))
    rw [scaleSum choices factor bound, Nat.mul_left_comm, Nat.pow_succ]
    exact Nat.mul_le_mul_left _ one

private theorem markov (l : List Nat) (q : Nat) :
    3^q * (l.filter fun a => decide (q ≤ a)).length ≤ (l.map fun h => 3^h).sum := by
  induction l with
  | nil => simp
  | cons a l ih =>
    by_cases yes : q ≤ a
    · simp only [List.filter_cons, decide_eq_true yes, if_true,
        List.length_cons, Nat.mul_succ, List.map_cons, List.sum_cons]
      have : 3^q ≤ 3^a := Nat.pow_le_pow_right (by decide) yes
      omega
    · simp [List.filter_cons, yes]
      exact Nat.le_trans ih (Nat.le_add_left _ _)

/-- Integer form of the upper tail bound for at least half hits. -/
theorem halfTail (choices : List I) (hit : List I → I → Bool)
    (rare : ∀ p, 4 * (choices.filter (hit p)).length ≤ choices.length)
    (past : List I) (n : Nat) :
    2^n * (3^((n+1)/2) *
      ((counts choices hit past n).filter fun h => decide ((n+1)/2 ≤ h)).length)
      ≤ (3 * choices.length)^n := by
  exact Nat.le_trans (Nat.mul_le_mul_left _ (markov _ _))
    (moment choices hit rare past n)

#print axioms scorePaid
#print axioms sampleCount
#print axioms moment
#print axioms halfTail

end RowCharge
