import Erase

/- Initially substitute all unique full children on both sides.
   The final update may also change unread parent coordinates. -/
namespace Reused
open Leading
variable {I : Type}

def midway (child : I → Bool) (old new : Word I) : Word I :=
  fun i => if child i then new i else old i

def stable (s : Net I) (u t : Word I) : Prop :=
  ∀ i, u (s i).a = t (s i).a ∧ u (s i).b = t (s i).b

theorem same {s : Net I} {u t : Word I} (h : stable s u t) :
    run s u = run s t := by
  funext i
  simp only [run, (h i).1, (h i).2]

def pinSite (s p : Net I) (f j i : I) : Prop :=
  i = f ∨ i = j ∨ ∃ t, (t = (p j).a ∨ t = (p j).b) ∧
    (i = (s t).a ∨ i = (s t).b)

variable {s p s' p' : Net I} {u v : Word I} {f j : I}
variable {a b : I → Bool}

theorem both (w : cert s p u v f j)
    (back : stable s' (run p' (midway b v (run s' u))) (midway a u (run p' v)))
    (fwd : stable p' (run s' (midway a u (run p' v))) (midway b v (run s' u)))
    (old : rows s p s' p' j)
    (pins : ∀ i, pinSite s p f j i →
      s' i = s i ∧ p' (s i).a = p (s i).a ∧ p' (s i).b = p (s i).b) :
    cert s' p' (run p' (midway b v (run s' u)))
      (run s' (midway a u (run p' v))) f j := by
  have ua (l : I) (eq : p' l = p l) : midway a u (run p' v) l = u l := by
    have h : run p' v l = u l := by
      rw [← w.2.2.1]
      simp only [run, eq]
    simp [midway, h]
  have va (i : I) (hi : pinSite s p f j i) :
      run s' (midway a u (run p' v)) i = v i := by
    obtain ⟨row, pa, pb⟩ := pins i hi
    have orig : run s u i = v i := congrFun w.2.1 i
    exact Eq.trans (by simp only [run, row, ua _ pa, ua _ pb]) orig
  refine ⟨(va _ (Or.inl rfl)).trans w.1, same back, same fwd, ?_⟩
  have eq := keep_failure (v := v) old (run s' (midway a u (run p' v))) (fun i hi =>
    ⟨va _ (.inr (.inr ⟨i, hi, .inl rfl⟩)), va _ (.inr (.inr ⟨i, hi, .inr rfl⟩))⟩)
  exact fun e => w.2.2.2 (eq.symm.trans (e.trans (va _ (.inr (.inl rfl)))))

#print axioms same
#print axioms both
end Reused
