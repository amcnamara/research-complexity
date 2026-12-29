import Std

/- At a fixed matching, evaluate the circuit on the diagonal (a),
   after flipping just the X copy (b), and after both flips (c).
   Every input of a gate includes the polarity of its incoming wire. -/
namespace MatchedCut

structure Three where
  a : Bool
  b : Bool
  c : Bool

def inverse (v : Three) : Three := ⟨!v.a, !v.b, !v.c⟩

-- ctrl is true for OR and false for AND.
def run (ctrl : Bool) (p : Three → Bool) : List Three → Bool
  | [] => !ctrl
  | v :: vs => if p v = ctrl then ctrl else run ctrl p vs

def winner (ctrl : Bool) (p : Three → Bool) : List Three → Option Nat
  | [] => none
  | v :: vs => if p v = ctrl then some 0 else (winner ctrl p vs).map Nat.succ

def gate (ctrl : Bool) (vs : List Three) : Three :=
  ⟨run ctrl Three.a vs, run ctrl Three.b vs, run ctrl Three.c vs⟩

def Stable (ctrl : Bool) (vs : List Three) :=
  winner ctrl Three.a vs = winner ctrl Three.c vs

def Turn (v : Three) := v.a = v.c ∧ v.a ≠ v.b

variable {ctrl : Bool} {vs : List Three}

private theorem reports (ctrl : Bool) (p : Three → Bool) (vs : List Three) :
    run ctrl p vs = if winner ctrl p vs = none then !ctrl else ctrl := by
  induction vs with
  | nil => simp [run, winner]
  | cons v vs ih =>
    by_cases h : p v = ctrl
    · simp [run, winner, h]
    · cases e : winner ctrl p vs <;> simp [e, run, winner, h, ih]

theorem paired (st : Stable ctrl vs) :
    (gate ctrl vs).a = (gate ctrl vs).c := by
  unfold Stable at st
  simp only [gate, reports, st]

theorem first_change (st : Stable ctrl vs)
    (changed : (gate ctrl vs).a ≠ (gate ctrl vs).b) :
    ∃ v ∈ vs, Turn v := by
  unfold Stable at st
  simp only [gate] at changed
  induction vs with
  | nil => exact (changed rfl).elim
  | cons v vs ih =>
    by_cases ha : v.a = ctrl <;> by_cases hc : v.c = ctrl
    · have hb : v.b ≠ ctrl := by
        intro hb
        simp [run, ha, hb] at changed
      exact ⟨v, by simp, ha.trans hc.symm, fun e => hb (e.symm.trans ha)⟩
    · cases e : winner ctrl Three.c vs <;> simp [winner, ha, hc, e] at st
    · cases e : winner ctrl Three.a vs <;> simp [winner, ha, hc, e] at st
    · by_cases hb : v.b = ctrl
      · have ac : v.a = v.c := by
          cases ctrl <;> cases a : v.a <;> cases c : v.c <;> simp_all
        exact ⟨v, by simp, ac, fun e => ha (e.trans hb)⟩
      · have st' : winner ctrl Three.a vs = winner ctrl Three.c vs := by
          cases e : winner ctrl Three.a vs <;> cases f : winner ctrl Three.c vs <;>
            simp [winner, ha, hc, e, f] at st ⊢
          exact st
        simp only [run, if_neg ha, if_neg hb] at changed
        obtain ⟨u, hu, h⟩ := ih st' changed
        exact ⟨u, List.mem_cons_of_mem _ hu, h⟩

def Cone (v : Three) (ends : List Three) :=
  (v.a ≠ v.b → ∃ x ∈ ends, x.a ≠ x.b) ∧
  (v.b ≠ v.c → ∃ x ∈ ends, x.b ≠ x.c)

theorem terminal (v : Three) : Cone v [v] :=
  ⟨fun h => ⟨v, by simp, h⟩, fun h => ⟨v, by simp, h⟩⟩

theorem earlier_cut (st : Stable ctrl vs) (quiet : (gate ctrl vs).a = (gate ctrl vs).b) :
    Cone (gate ctrl vs) [] :=
  ⟨fun h => (h quiet).elim, fun h => (h (quiet.symm.trans (paired st))).elim⟩

theorem negate {v ends} (h : Cone v ends) : Cone (inverse v) ends := by
  simpa [inverse, Cone] using h

private theorem wire (p q : Three → Bool)
    (ne : run ctrl p vs ≠ run ctrl q vs) : ∃ v ∈ vs, p v ≠ q v := by
  induction vs with
  | nil => exact (ne rfl).elim
  | cons v vs ih =>
    by_cases h : p v = q v
    · by_cases s : q v = ctrl
      · simp [run, h, s] at ne
      · obtain ⟨w, hw, diff⟩ := ih (by simpa [run, h, s] using ne)
        exact ⟨w, List.mem_cons_of_mem _ hw, diff⟩
    · exact ⟨v, by simp, h⟩

theorem widen {v s t} (h : Cone v s) (inc : ∀ x ∈ s, x ∈ t) : Cone v t := by
  constructor
  · intro ne
    obtain ⟨x, hx, d⟩ := h.1 ne
    exact ⟨x, inc x hx, d⟩
  · intro ne
    obtain ⟨x, hx, d⟩ := h.2 ne
    exact ⟨x, inc x hx, d⟩

theorem propagate {ends : List Three} (h : ∀ v ∈ vs, Cone v ends) :
    Cone (gate ctrl vs) ends := by
  constructor
  · intro ne
    obtain ⟨v, hv, e⟩ := wire (ctrl := ctrl) (vs := vs) Three.a Three.b ne
    exact (h v hv).1 e
  · intro ne
    obtain ⟨v, hv, e⟩ := wire (ctrl := ctrl) (vs := vs) Three.b Three.c ne
    exact (h v hv).2 e

theorem same_child (st : Stable ctrl vs)
    (changed : (gate ctrl vs).a ≠ (gate ctrl vs).b)
    (allowed : List Three → Prop)
    (cover : ∀ v ∈ vs, ∃ ends, allowed ends ∧ Cone v ends) :
    ∃ v ∈ vs, ∃ ends, allowed ends ∧ Cone v ends ∧ Turn v ∧
      (∃ x ∈ ends, x.a ≠ x.b) ∧ (∃ y ∈ ends, y.b ≠ y.c) := by
  obtain ⟨v, hv, turn⟩ := first_change st changed
  obtain ⟨ends, ok, cone⟩ := cover v hv
  exact ⟨v, hv, ends, ok, cone, turn, cone.1 turn.2,
    cone.2 (fun e => turn.2 (turn.1.trans e.symm))⟩

#print axioms first_change
#print axioms earlier_cut
#print axioms propagate
#print axioms same_child
end MatchedCut
