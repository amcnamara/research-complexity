import Std

/- At a fixed word a positive circuit with one open input is represented
   by its two frozen outputs. The guard records the input of the removed NOT. -/
namespace Pivots

structure Port where
  low : Bool
  high : Bool
  guard : Bool
  ordered : low = true → high = true

def plug (p : Port) (b : Bool) : Bool := if b then p.high else p.low
def live (p : Port) : Bool := p.low != p.high
def correct (h : Bool) (p : Port) : Prop := plug p (!p.guard) = h

theorem split (h : Bool) (p : Port) (ok : correct h p) (b : Bool) :
    plug p b = (if live p then b else h) ∧ (live p = true → p.guard = !h) := by
  rcases p with ⟨lo, hi, g, ord⟩
  cases lo <;> cases hi <;> cases g <;> cases h <;>
    simp_all [correct, plug, live] <;> exact Bool.noConfusion (ord rfl)

theorem nest (h b : Bool) (ps : List Port) (ok : ∀ p ∈ ps, correct h p) :
    ps.foldr plug b = (if ps.all live then b else h) := by
  induction ps with
  | nil => simp
  | cons p ps ih =>
    have hp := (split h p (ok p (by simp)) (ps.foldr plug b)).1
    have ht := ih (fun q hq => ok q (by simp [hq]))
    rw [List.foldr_cons, hp, ht, List.all_cons]
    cases live p <;> simp

theorem guards (h : Bool) (ps : List Port) (ok : ∀ p ∈ ps, correct h p)
    (allLive : ps.all live = true) (p : Port) (mem : p ∈ ps) : p.guard = !h :=
  (split h p (ok p mem) false).2 (List.all_eq_true.mp allLive p mem)

#print axioms split
#print axioms nest
#print axioms guards

end Pivots
