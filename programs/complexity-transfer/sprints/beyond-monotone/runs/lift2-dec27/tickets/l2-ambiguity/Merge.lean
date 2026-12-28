/- Actual transcript, comparison boundary, cut producer and proposed
   NOT output. The last two fields are unrestricted after disagreement. -/
namespace SerialMerge

structure Step where
  actual : Bool
  target : Bool
  producer : Bool
  supply : Bool

def Through : List Step → Prop
  | [] => True
  | u :: us => u.producer = u.actual ∧ u.supply = !u.target ∧
      (u.actual = u.target → Through us)

def lexGE : List Step → Bool
  | [] => true
  | u :: us => if u.actual = u.target then lexGE us else u.actual

def folded : List Step → Bool
  | [] => true
  | u :: us => (u.producer && u.supply) ||
      ((u.producer || u.supply) && folded us)

theorem exact_fold (us : List Step) (h : Through us) :
    folded us = lexGE us := by
  induction us with
  | nil => rfl
  | cons u us ih =>
    obtain ⟨hp, hb, ht⟩ := h
    rw [folded, lexGE, hp, hb]
    by_cases he : u.actual = u.target
    · rw [if_pos he, he, ih (ht he)]
      cases u.target <;> rfl
    · rw [if_neg he]
      cases h₁ : u.actual <;> cases h₂ : u.target <;>
        simp_all

theorem exact_replay (us : List Step) (h : Through us)
    (tie : ∀ u ∈ us, u.actual = u.target) :
    ∀ u ∈ us, u.producer = u.actual ∧ u.supply = !u.actual := by
  induction us with
  | nil => simp
  | cons u us ih =>
    obtain ⟨hp, hb, ht⟩ := h
    have he := tie u (List.mem_cons_self ..)
    intro v hv
    rcases List.mem_cons.mp hv with hv | hv
    · subst v
      exact ⟨hp, hb.trans (congrArg Bool.not he.symm)⟩
    · exact ih (ht he) (fun z hz => tie z (List.mem_cons_of_mem _ hz)) v hv

#print axioms exact_fold
#print axioms exact_replay
end SerialMerge
