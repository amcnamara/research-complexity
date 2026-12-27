import Actual

/-!
Use the original rows and table transitions, including every repeated
query, even if the counting graph deleted the edge to that query.
-/

namespace FullRead.Machine
open Adaptive (Plan Node Dest Entry Report decode follow rows)

variable {n k r : ℕ} {S : Type} (M : Machine n S)

theorem restore [DecidableEq S] (quota : M.budget) (cap : M.limited k)
    (V : Table n) (pad : Fin n) (name : Node S → Dest r) (entries : Fin r → Entry n r)
    (ok : (M.freezeTable V).records M.answer name entries pad
      ((M.freezeTable V).chosen (length n) M.initial (n^2) k))
    (a : Addr n) (u t : ℕ) (time : t+u = length n) :
    follow entries a (n^2-M.reads (diag a V) t)
        ((M.freezeTable V).skip M.answer name u (M.run (diag a V) t)) =
      M.answer (M.run (diag a V) (length n)) := by
  induction u generalizing t with
  | zero =>
    rw [Nat.add_zero] at time
    cases n^2-M.reads (diag a V) t <;> simp [Plan.skip,follow,time]
  | succ u ih =>
    have next := ih (t+1) (by omega)
    have step := M.frozen_step a V time
    rw [← step,reads] at next
    have clock : length n-(u+1) = t := by omega
    cases e : M.wire t (M.run (diag a V) t) with
    | inr j =>
      have off : (M.freezeTable V).ask (u+1) (M.run (diag a V) t) = none := by
        simp [freezeTable,clock,e]
      have stay (v : Bool) : (M.freezeTable V).edge (u+1) (M.run (diag a V) t) v =
          (M.freezeTable V).edge (u+1) (M.run (diag a V) t) false := by
        simp [Plan.edge,off]
      rw [stay,e] at next
      simpa [Plan.skip,off] using next
    | inl p =>
      have onBit : (M.freezeTable V).ask (u+1) (M.run (diag a V) t) = some p.2 := by
        simp [freezeTable,clock,e]
      obtain ⟨mem,room⟩ := M.actual_test a V quota cap time (by rw [onBit]; rfl)
      obtain ⟨j,hn,hr⟩ := ok _ mem
      rw [e] at next
      have fuel : n^2-M.reads (diag a V) t = n^2-(M.reads (diag a V) t+1)+1 := by omega
      rw [fuel]
      simpa [Plan.skip,onBit,hn,follow,hr,Plan.entry,show diag a V (.inl p) = a p.2 from rfl] using next

theorem encode_runs [Fintype S] (hn : 0 < n) (quota : M.budget) (cap : M.limited k)
    (V : Table n) :
    ∃ m : Report n (rows (n^2) k (Fintype.card S)), ∀ a,
      decode (n^2) m a = M.answer (M.run (diag a V) (length n)) := by
  classical
  let P := M.freezeTable V
  have small := P.chosen_count (length n) M.initial (n^2) k (by positivity)
  obtain ⟨name,entries,ok⟩ := P.rows_exist M.answer _ small ⟨0,hn⟩
  refine ⟨(P.skip M.answer name (length n) M.initial,entries),fun a => ?_⟩
  exact M.restore quota cap V ⟨0,hn⟩ name entries ok a (length n) 0 (by simp)

#print axioms encode_runs
end FullRead.Machine
