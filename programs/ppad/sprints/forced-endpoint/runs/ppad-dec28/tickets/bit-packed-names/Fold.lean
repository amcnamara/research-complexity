import Erase

/- At a fixed mutual pair, substitute all changed coordinates of one
   endpoint in the opposite map. Only the composed outputs have to agree. -/
namespace Packed
open Leading
variable {I : Type}

def update (d : I → Bool) (old fresh : Word I) : Word I :=
  fun i => if d i then fresh i else old i

def folded (r j : Net I) (d : I → Bool) (x y : Word I) :=
  run j (update d y (run r x))

theorem exactUpdate {old fresh : Word I} {d : I → Bool}
    (a : agrees fresh old (fun i => d i = true)) :
    update d old fresh = fresh := by
  funext i
  by_cases h : d i = true
  · simp [update, h]
  · simp [update, h, a i h]

variable {s p s' p' : Net I} {u v : Word I} {first j : I} {d : I → Bool}

theorem foldP (w : cert s p u v first j)
    (back : agrees (run p' v) u (fun i => d i = true))
    (through : folded p' s' d v u = v)
    (h : rows s p s' p' j) :
    cert s' p' (run p' v) v first j := by
  unfold folded at through
  rw [exactUpdate back] at through
  refine ⟨w.1, through, rfl, ?_⟩
  have eq := keep_failure (v := v) h v (fun _ _ => ⟨rfl,rfl⟩)
  exact fun e => w.2.2.2 (eq.symm.trans e)

theorem foldS (w : cert s p u v first j)
    (fwd : agrees (run s' u) v (fun i => d i = true))
    (through : folded s' p' d u v = u)
    (h : rows s p s' p' j) (pin : pinned s p s' first j) :
    cert s' p' u (run s' u) first j := by
  unfold folded at through
  rw [exactUpdate fwd] at through
  have same (i : I) (row : s' i = s i) : run s' u i = v i := by
    rw [← w.2.1]
    simp only [run, row]
  refine ⟨(same _ pin.1).trans w.1, rfl, through, ?_⟩
  have eq := keep_failure (v := v) h (run s' u) (fun i hi =>
    ⟨same _ (pin.2.2 i hi).1, same _ (pin.2.2 i hi).2⟩)
  exact fun e => w.2.2.2 (eq.symm.trans (e.trans (same _ pin.2.1)))

#print axioms exactUpdate
#print axioms foldP
#print axioms foldS
end Packed
