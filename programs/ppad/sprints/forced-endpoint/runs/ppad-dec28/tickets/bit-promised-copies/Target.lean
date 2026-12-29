import Std

/- Finite incidence argument for a promised target, independent of the
   source graph or of any correspondence between the two graphs. -/
namespace Promised.Target

variable {V : Type} (s p : V → V)

theorem capacity (xs ys : List V) (nd : xs.Nodup)
    (pairs : ∀ x ∈ xs, s x ∈ ys ∧ p (s x) = x) :
    xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp nd
    obtain ⟨here, eq⟩ := pairs x (by simp)
    have rest : ∀ y ∈ xs, s y ∈ ys.erase (s x) ∧ p (s y) = y := by
      intro y hy
      obtain ⟨mem, back⟩ := pairs y (by simp [hy])
      have ne : s y ≠ s x := by
        intro h
        rw [h, eq] at back
        exact fresh (back.symm ▸ hy)
      exact ⟨(List.mem_erase_of_ne ne).mpr mem, back⟩
    have bound := ih _ tail rest
    rw [List.length_erase_of_mem here] at bound
    have pos : 0 < ys.length := by
      cases ys <;> simp_all
    simp only [List.length_cons]
    omega

def sink (v : V) := s (p v) = v ∧ p (s v) ≠ v

def answer (o v : V) := v ≠ o ∧ ¬ (p (s v) = v ↔ s (p v) = v)

theorem sink_answer (o : V) (valid : p (s o) = o)
    (v : V) (h : sink s p v) : answer s p o v := by
  exact ⟨fun eq => h.2 (eq.symm ▸ valid), fun same => h.2 (same.mpr h.1)⟩

theorem has_sink (all : List V) (nd : all.Nodup) (cover : ∀ x, x ∈ all)
    (o : V) (h0 : p o = o) (move : s o ≠ o) (valid : p (s o) = o) :
    ∃ v, sink s p v := by
  classical
  let active := all.filter (fun x => decide (p (s x) = x))
  have mem (x) : x ∈ active ↔ p (s x) = x := by
    simp [active, cover x]
  have known := (mem o).mpr valid
  have unique : active.Nodup := nd.sublist (List.filter_sublist)
  apply Classical.byContradiction
  intro none
  have pairs : ∀ x ∈ active, s x ∈ active.erase o ∧ p (s x) = x := by
    intro x hx
    have back := (mem x).mp hx
    have ne : s x ≠ o := by
      intro hs
      rw [hs, h0] at back
      exact move (back.symm ▸ hs)
    refine ⟨(List.mem_erase_of_ne ne).mpr ((mem _).mpr ?_), back⟩
    apply Classical.byContradiction
    intro broken
    exact none ⟨s x, congrArg s back, broken⟩
  have bound := capacity s p _ _ unique pairs
  rw [List.length_erase_of_mem known] at bound
  have pos : 0 < active.length := by
    exact List.length_pos_of_mem known
  omega

theorem transfer (all : List V) (nd : all.Nodup) (cover : ∀ x, x ∈ all)
    (o : V) (h0 : p o = o) (move : s o ≠ o) (valid : p (s o) = o)
    (colour : V → Bool) (b : Bool)
    (agree : ∀ v, answer s p o v → colour v = b) :
    (∃ v, sink s p v ∧ colour v = true) ↔ b = true := by
  constructor
  · rintro ⟨v, hv, red⟩
    exact (agree v (sink_answer s p o valid v hv)).symm.trans red
  · intro hb
    obtain ⟨v, hv⟩ := has_sink s p all nd cover o h0 move valid
    exact ⟨v, hv, (agree v (sink_answer s p o valid v hv)).trans hb⟩

#print axioms capacity
#print axioms transfer
end Promised.Target
