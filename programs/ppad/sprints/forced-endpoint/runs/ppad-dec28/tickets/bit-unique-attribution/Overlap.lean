import Std

/- The history is in reverse order. Each red table agrees with the final blue
table on every already exposed address. The chosen answers are arbitrary. -/
namespace ColourOverlap

variable {K V : Type} [DecidableEq K]

structure Record (K V : Type) where
  rows : List K
  data : K → V

def Agrees (r : Record K V) (blue : K → V) (sites : List K) : Prop :=
  ∀ i ∈ r.rows, i ∈ sites → r.data i = blue i

def Honest (blue : K → V) : List (Record K V) → Prop
  | [] => True
  | r :: earlier =>
    (∀ e ∈ earlier, ∀ i ∈ e.rows, r.data i = blue i) ∧ Honest blue earlier

theorem compatible (blue : K → V) (hist : List (Record K V)) (sites : List K)
    (ok : Honest blue hist) (long : sites.length < hist.length) :
    ∃ r ∈ hist, Agrees r blue sites := by
  induction hist generalizing sites with
  | nil => simp at long
  | cons r earlier ih =>
    rw [Honest] at ok
    by_cases agree : Agrees r blue sites
    · exact ⟨r, by simp, agree⟩
    · unfold Agrees at agree
      simp only [Classical.not_forall] at agree
      obtain ⟨i, _, hi, conflict⟩ := agree
      have pos := List.length_pos_of_mem hi
      rw [List.length_cons] at long
      have smaller : (sites.erase i).length < earlier.length := by
        rw [List.length_erase_of_mem hi]
        omega
      obtain ⟨e, he, tail⟩ := ih (sites.erase i) ok.2 smaller
      refine ⟨e, List.mem_cons_of_mem _ he, ?_⟩
      intro j hj inSites
      have ne : j ≠ i := by
        rintro rfl
        exact conflict (ok.1 e he j hj)
      exact tail j hj ((List.mem_erase_of_ne ne).mpr inSites)

/-- Forced sources and sinks are a and b. The rest are unpinned. After
pairing the smaller free side, pad to four ends of each orientation. -/
theorem endpoint_counts (a b x y : Nat) (src : 1 ≤ a) (few : a ≤ 3)
    (sinks : b ≤ 4) (balance : a + x = b + y) :
    let t := max a b
    a + (x - min x y) = t ∧ b + (y - min x y) = t ∧
    4 - t ≤ 3 ∧ t + (4 - t) = 4 ∧ (4 - t = 0 → b = 4) := by
  dsimp
  omega

#print axioms compatible
#print axioms endpoint_counts
end ColourOverlap
