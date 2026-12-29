import Std

/- On the one-hot family a whole vertex query depends on at most one switch.
The all-false run below is only a transcript, with no correctness requirement. -/
namespace SourceList

inductive Tree (K : Type) where
  | output (i : K)
  | ask (i : K) (next : Bool → Tree K)

variable {K : Type} [DecidableEq K]

def value (input : K → Bool) : Tree K → K
  | .output i => i
  | .ask i next => value input (next (input i))

def misses : Tree K → List K
  | .output _ => []
  | .ask i next => i :: misses (next false)

def singleton (i : K) : K → Bool := fun j => decide (j = i)

theorem replay (t : Tree K) (i : K) (h : i ∉ misses t) :
    value (singleton i) t = value (fun _ => false) t := by
  induction t with
  | output => rfl
  | ask j next ih =>
    simp only [misses, List.mem_cons, not_or] at h
    have hj : singleton i j = false := by simp [singleton, Ne.symm h.1]
    simp only [value, hj]
    exact ih false h.2

private theorem count_le (xs ys : List K) (nd : xs.Nodup)
    (cover : ∀ i ∈ xs, i ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons j xs ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp nd
    have hj := cover j (by simp)
    have sub : ∀ i ∈ xs, i ∈ ys.erase j := by
      intro i h
      have ne : i ≠ j := by rintro rfl; exact fresh h
      exact (List.mem_erase_of_ne ne).mpr (cover i (List.mem_cons_of_mem _ h))
    have bound := ih (ys.erase j) tail sub
    have pos := List.length_pos_of_mem hj
    rw [List.length_erase_of_mem hj] at bound
    rw [List.length_cons]
    omega

/-- A correct list identifies the singleton. Only the final guess can be untested.
Filter the distinct candidates to count each tested switch only once. -/
theorem list_cost (t : Tree K) (xs : List K) (nd : xs.Nodup)
    (ok : ∀ i ∈ xs, value (singleton i) t = i) :
    xs.length ≤ (xs.filter (fun j => decide (j ∈ misses t))).length + 1 := by
  let guess := value (fun _ => false) t
  change xs.length ≤ (guess :: (xs.filter (fun j => decide (j ∈ misses t)))).length
  apply count_le _ _ nd
  intro i hi
  by_cases seen : i ∈ misses t
  · simp [seen, hi]
  · exact List.mem_cons.mpr (.inl ((ok i hi).symm.trans (replay t i seen)))

#print axioms replay
#print axioms list_cost

end SourceList
