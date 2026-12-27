import Inspect

/-!
The zero path must hit each group even adaptively.
A fixed observation must contain at least one different label per row.
-/
namespace Inspect

variable {V : Type} {P : Family V} {k N : Nat} {z : Word V}

/-- Collect just the reads on one live path, counting repetitions. -/
theorem path (tree : Reads k P) (live : P z) :
    ∃ L : List V, L.length ≤ k ∧ ∀ x, P x → agree L x z → x = z := by
  induction tree with
  | leaf unique => exact ⟨[], Nat.zero_le _, fun x h _ => unique x z h live⟩
  | ask v _ ih =>
    obtain ⟨L, size, id⟩ := ih (z v) ⟨live, rfl⟩
    refine ⟨v :: L, Nat.succ_le_succ size, ?_⟩
    intro x hx same
    exact id x ⟨hx, same v (by simp)⟩ (fun u hu => same u (by simp [hu]))

private theorem count (L : List V) (n : Nat) (mark : Nat → V → Prop)
    (covers : ∀ i < n, ∃ v ∈ L, mark i v)
    (exclusive : ∀ i < n, ∀ j < n, ∀ v, mark i v → mark j v → i = j) :
    n ≤ L.length := by
  classical
  induction n generalizing L with
  | zero => simp
  | succ n ih =>
    obtain ⟨v, hv, hn⟩ := covers n (by omega)
    have sub : n ≤ (L.erase v).length := by
      apply ih
      · intro i hi
        obtain ⟨w, hw, h⟩ := covers i (by omega)
        have ne : w ≠ v := by
          intro e
          subst w
          exact (Nat.ne_of_lt hi) (exclusive i (by omega) n (by omega) v h hn)
        exact ⟨w, (List.mem_erase_of_ne ne).mpr hw, h⟩
      · intro i hi j hj
        exact exclusive i (by omega) j (by omega)
    rw [List.length_erase_of_mem hv] at sub
    have := List.length_pos_of_mem hv
    omega

/-- Take one accepted unit input per group. No wire changes from zero
on two of the representatives. -/
theorem groupDepth (tree : Reads k P) (live : P z) (unit : Fin N → Word V)
    (yes : ∀ i, P (unit i)) (diff : ∀ i, unit i ≠ z)
    (one : ∀ i j v, unit i v ≠ z v → unit j v ≠ z v → i = j) :
    N ≤ k := by
  obtain ⟨L, size, separate⟩ := path tree live
  refine Nat.le_trans (count L N (fun i v => ∃ hi : i < N, unit ⟨i,hi⟩ v ≠ z v) ?_ ?_) size
  · intro i hi
    apply Classical.byContradiction
    intro none
    exact diff ⟨i, hi⟩ (separate _ (yes _) (fun v hv =>
      Classical.byContradiction fun ne => none ⟨v, hv, hi, ne⟩))
  intro i hi j hj v mi mj
  obtain ⟨_, mi⟩ := mi
  obtain ⟨_, mj⟩ := mj
  exact congrArg Fin.val (one ⟨i, hi⟩ ⟨j, hj⟩ v mi mj)

/-- The label of v is the set of unit inputs changing its value. -/
def label (z : Word V) (unit : Fin N → Word V) (v : V) (i : Fin N) :=
  unit i v ≠ z v

def inside (z : Word V) (unit : Fin N → Word V) (u v : V) :=
  ∀ i, label z unit u i → label z unit v i

def laminar (z : Word V) (unit : Fin N → Word V) :=
  ∀ u v i, label z unit u i → label z unit v i →
    inside z unit u v ∨ inside z unit v u

def smallest (z : Word V) (unit : Fin N → Word V) (L : List V) (i : Fin N) (v : V) :=
  label z unit v i ∧ ∀ w ∈ L, label z unit w i → inside z unit v w

private theorem leastLabel {unit : Fin N → Word V} (nest : laminar z unit)
    (L : List V) (i : Fin N) (hit : ∃ v ∈ L, label z unit v i) :
    ∃ v ∈ L, smallest z unit L i v := by
  induction L with
  | nil =>
    obtain ⟨_, h, _⟩ := hit
    contradiction
  | cons v L ih =>
    by_cases yes : ∃ w ∈ L, label z unit w i
    · obtain ⟨u, hu, au, least⟩ := ih yes
      by_cases sub : label z unit v i → inside z unit u v
      · refine ⟨u, by simp [hu], au, ?_⟩
        intro w hw
        rcases List.mem_cons.mp hw with e | h
        · subst w
          exact sub
        exact least w h
      have av : label z unit v i := Classical.byContradiction (fun no =>
        sub (fun e => (no e).elim))
      have vu := (nest v u i av au).resolve_right (sub ∘ fun t _ => t)
      refine ⟨v, by simp, av, ?_⟩
      intro w hw aw j h
      rcases List.mem_cons.mp hw with e | h'
      · subst w
        exact h
      exact least w h' aw j (vu j h)
    obtain ⟨w, hw, aw⟩ := hit
    have e := (List.mem_cons.mp hw).resolve_right (fun h => yes ⟨w, h, aw⟩)
    subst w
    refine ⟨v, by simp, aw, ?_⟩
    intro u hu au j h
    have eq := (List.mem_cons.mp hu).resolve_right (fun h' => yes ⟨u, h', au⟩)
    subst u
    exact h

private theorem eqOnWire {x y b : Bool} (change : x ≠ b ↔ y ≠ b) : x = y := by
  cases x <;> cases y <;> cases b <;> simp_all

/-- A nonadaptive list recovering zero and all unit inputs must have
at least N entries. The same applies to the list of distinct questions
appearing anywhere on the live paths of an adaptive tree. -/
theorem fixedWidth (L : List V) (unit : Fin N → Word V) (nest : laminar z unit)
    (seen : ∀ i, ¬ agree L (unit i) z)
    (identified : ∀ i j, agree L (unit i) (unit j) → i = j) :
    N ≤ L.length := by
  apply count L N (fun i v => ∃ hi : i < N, smallest z unit L ⟨i,hi⟩ v)
  · intro i hi
    have hit : ∃ v ∈ L, label z unit v ⟨i,hi⟩ := by
      apply Classical.byContradiction
      intro none
      exact seen ⟨i, hi⟩ (fun v hv =>
        Classical.byContradiction fun ne => none ⟨v, hv, ne⟩)
    obtain ⟨v, hv, low⟩ := leastLabel nest L _ hit
    exact ⟨v, hv, hi, low⟩
  intro i hi j hj v mi mj
  obtain ⟨_, ai, li⟩ := mi
  obtain ⟨_, aj, lj⟩ := mj
  have eq : agree L (unit ⟨i,hi⟩) (unit ⟨j,hj⟩) := by
    intro w hw
    exact eqOnWire (b := z w) ⟨fun h => li w hw h _ aj, fun h => lj w hw h _ ai⟩
  exact congrArg Fin.val (identified _ _ eq)

#print axioms groupDepth
#print axioms fixedWidth
end Inspect
