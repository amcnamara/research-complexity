import Std

namespace TwoLists

variable {V U K : Type}

-- z is the common trajectory in retained coordinates. A full step on
-- the embedded trajectory may fail even if its projection is reciprocal.
def good (e : U → V) (F G : V → V) (z : Nat → U) (i : Nat) : Prop :=
  F (e (z i)) = e (z (i+1)) ∧ G (e (z (i+1))) = e (z i)

def first (test : Nat → Prop) (i : Nat) : Prop :=
  test i ∧ ∀ j, j < i → ¬test j

theorem path_exit (e : U → V) (proj : V → U) (F G : V → V)
    (z : Nat → U) (path : Nat → V) (n : Nat)
    (trajectory : ∀ i, proj (F (e (z i))) = z (i+1))
    (small : (∀ v, e (proj (F v)) = F v) ∨ (∀ v, e (proj (G v)) = G v))
    (start : path 0 = e (z 0))
    (steps : ∀ i, i ≤ n → F (path i) = path (i+1) ∧ G (path (i+1)) = path i)
    (stop : G (F (path (n+1))) ≠ path (n+1)) :
    ∃ i, first (fun j => ¬good e F G z j) i ∧
      (proj (path (n+1)) = z i ∨ proj (path (n+1)) = z (i+1)) := by
  have interior (i : Nat) (hi : i ≤ n) : path i = e (z i) := by
    induction i with
    | zero => exact start
    | succ i ih =>
      have step := steps i (by omega)
      have inside : e (proj (path (i+1))) = path (i+1) := by
        rcases small with hf | hg
        · rw [← step.1]
          exact hf _
        · rw [← (steps (i+1) hi).2]
          exact hg _
      rw [← inside, ← step.1, ih (by omega), trajectory]
  have before (j : Nat) (hj : j < n) : good e F G z j := by
    unfold good
    rw [← interior j (by omega), ← interior (j+1) (by omega)]
    exact steps j (by omega)
  have terminal : proj (path (n+1)) = z (n+1) := by
    rw [← (steps n (by omega)).1, interior n (by omega), trajectory]
  by_cases lastStep : good e F G z n
  · have last : path (n+1) = e (z (n+1)) := by
      rw [← (steps n (by omega)).1, interior n (by omega), lastStep.1]
    refine ⟨n+1, ⟨?_, ?_⟩, Or.inl terminal⟩
    · intro next
      apply stop
      rw [last, next.1, next.2]
    · intro j hj deny
      by_cases eq : j = n
      · exact deny (eq.symm ▸ lastStep)
      · exact deny (before j (by omega))
  · exact ⟨n, ⟨lastStep, fun j hj deny => deny (before j hj)⟩, Or.inr terminal⟩

-- A failed transition is a projected mismatch or an outside output.
theorem split (e : U → V) (proj : V → U) (F G : V → V) (z : Nat → U)
    (retract : ∀ u, proj (e u) = u) (i : Nat)
    (trajectory : proj (F (e (z i))) = z (i+1)) :
    ¬good e F G z i ↔ proj (G (e (z (i+1)))) ≠ z i ∨
        e (proj (F (e (z i)))) ≠ F (e (z i)) ∨
        e (proj (G (e (z (i+1))))) ≠ G (e (z (i+1))) := by
  constructor
  · intro fail
    by_cases h : proj (G (e (z (i+1)))) = z i
    · right
      by_cases k : e (proj (F (e (z i)))) = F (e (z i))
      · right
        intro l
        rw [trajectory] at k
        rw [h] at l
        exact fail ⟨k.symm, l.symm⟩
      · exact Or.inl k
    · exact Or.inl h
  · intro fail ok
    rw [ok.1, ok.2, retract, retract] at fail
    simp at fail

-- Pick a time once per local pattern. The choice is independent of
-- which patterns are enabled by a specific old print.
noncomputable def index (test : Nat → Prop) : Nat := by
  classical
  exact if h : ∃ i, first test i then Classical.choose h else 0

theorem index_eq {test : Nat → Prop} {i : Nat} (hi : first test i) :
    index test = i := by
  have someTime : ∃ n, first test n := ⟨i, hi⟩
  have hc := Classical.choose_spec someTime
  unfold index
  rw [dif_pos someTime]
  rcases Nat.lt_trichotomy (Classical.choose someTime) i with left | eq | right
  · exact False.elim (hi.2 _ left hc.1)
  · exact eq
  · exact False.elim (hc.2 _ right hi.1)

noncomputable def labels (keys : List K) (fire : K → Nat → Prop) (z : Nat → U) :=
  keys.map (fun k => z (index (fire k))) ++
  keys.map (fun k => z (index (fire k)+1))

theorem size (keys : List K) (fire : K → Nat → Prop) (z : Nat → U) :
    (labels keys fire z).length = 2 * keys.length := by
  simp [labels, Nat.two_mul]

theorem cover (keys : List K) (fire : K → Nat → Prop) (z : Nat → U)
    (enabled : K → Prop) (broken : Nat → Prop)
    (localize : ∀ j, broken j ↔ ∃ k ∈ keys, enabled k ∧ fire k j)
    (ans : U) (exit : ∃ i, first broken i ∧ (ans = z i ∨ ans = z (i+1))) :
    ans ∈ labels keys fire z := by
  obtain ⟨i, hi, candidate⟩ := exit
  obtain ⟨k, hk, on, occurs⟩ := (localize i).mp hi.1
  have earliest : first (fire k) i :=
    ⟨occurs, fun j hj earlier => hi.2 j hj ((localize j).mpr ⟨k, hk, on, earlier⟩)⟩
  have atI := index_eq earliest
  unfold labels
  rw [List.mem_append]
  rcases candidate with here | next
  · left
    exact List.mem_map.mpr ⟨k, hk, by rw [atI, here]⟩
  · right
    exact List.mem_map.mpr ⟨k, hk, by rw [atI, next]⟩

#print axioms split
#print axioms path_exit
#print axioms cover
#print axioms size
end TwoLists
