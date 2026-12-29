import Std

/- Rekey the two vertices of a witnessed red sink when one map
   ignores a set of coordinates. All vertices here are target labels. -/
namespace Leading

structure Row (I : Type) where
  a : I
  b : I
  table : Bool → Bool → Bool

abbrev Net (I : Type) := I → Row I
abbrev Word (I : Type) := I → Bool

variable {I : Type}

def run (s : Net I) (u : Word I) : Word I :=
  fun i => (s i).table (u (s i).a) (u (s i).b)

def avoids (s : Net I) (d : I → Prop) :=
  ∀ i, ¬d (s i).a ∧ ¬d (s i).b

def agrees (u v : Word I) (d : I → Prop) := ∀ i, ¬d i → u i = v i

theorem insensitive {s : Net I} {u v : Word I} {d : I → Prop}
    (a : avoids s d) (h : agrees u v d) : run s u = run s v := by
  funext i
  simp only [run, h _ (a i).1, h _ (a i).2]

def cert (s p : Net I) (u v : Word I) (first j : I) :=
  v first = true ∧ run s u = v ∧ run p v = u ∧ run p (run s v) j ≠ v j

variable {s p s' p' : Net I} {u v : Word I} {first j : I} {d : I → Prop}

def rows (s p s' p' : Net I) (j : I) :=
  p' j = p j ∧ s' (p j).a = s (p j).a ∧ s' (p j).b = s (p j).b

theorem keep_failure (h : rows s p s' p' j) (w : Word I)
    (agree : ∀ i, i = (p j).a ∨ i = (p j).b →
       w (s i).a = v (s i).a ∧ w (s i).b = v (s i).b) :
    run p' (run s' w) j = run p (run s v) j := by
  have a := agree _ (Or.inl rfl)
  have b := agree _ (Or.inr rfl)
  simp only [run, h.1, h.2.1, h.2.2, a.1, a.2, b.1, b.2]

theorem eraseP (w : cert s p u v first j) (a : avoids s' d)
    (fwd : run s' u = v) (back : agrees (run p' v) u d)
    (h : rows s p s' p' j) :
    cert s' p' (run p' v) v first j := by
  refine ⟨w.1, (insensitive a back).trans fwd, rfl, ?_⟩
  have eq := keep_failure (v := v) h v (fun _ _ => ⟨rfl,rfl⟩)
  exact fun e => w.2.2.2 (eq.symm.trans e)

def pinned (s p s' : Net I) (first j : I) :=
  s' first = s first ∧ s' j = s j ∧
   ∀ i, i = (p j).a ∨ i = (p j).b →
     s' (s i).a = s (s i).a ∧ s' (s i).b = s (s i).b

theorem eraseS (w : cert s p u v first j) (a : avoids p' d)
    (fwd : agrees (run s' u) v d) (back : run p' v = u)
    (h : rows s p s' p' j) (pin : pinned s p s' first j) :
    cert s' p' u (run s' u) first j := by
  have atRow (i : I) (same : s' i = s i) : run s' u i = v i := by
    rw [← w.2.1]
    simp only [run, same]
  refine ⟨(atRow _ pin.1).trans w.1, rfl, (insensitive a fwd).trans back, ?_⟩
  have eq := keep_failure (v := v) h (run s' u) (fun i hi =>
    ⟨atRow _ (pin.2.2 i hi).1, atRow _ (pin.2.2 i hi).2⟩)
  exact fun e => w.2.2.2 (eq.symm.trans (e.trans (atRow _ pin.2.1)))

#print axioms insensitive
#print axioms keep_failure
#print axioms eraseP
#print axioms eraseS
end Leading
