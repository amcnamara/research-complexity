import Std

namespace Timeline

variable {V : Type}

-- At layer i the second sample uses one record. That record already
-- has first-sample intervals with timestamps on the same timeline.
structure Trace (V : Type) where
  support : Nat → V → Prop
  asks : Nat → V → Prop
  span : Nat → V → Nat × Nat
  positive : ∀ i v, asks i v → support i v ∧
      (span i v).1 ≤ i ∧ i ≤ (span i v).2
  step : ∀ i j v, i < j → support i v → asks j v →
      support (i+1) v ∧ span i v = span (i+1) v

variable (t : Trace V)

theorem carry {i j : Nat} {v : V} (a : t.asks i v) (b : t.asks j v) (k : Nat)
    (lo : i ≤ k) (hi : k ≤ j) : t.support k v ∧ t.span i v = t.span k v := by
  induction k with
  | zero =>
    have iz : i = 0 := Nat.eq_zero_of_le_zero lo
    subst i
    exact ⟨(t.positive 0 v a).1, rfl⟩
  | succ k ih =>
    by_cases same : i = k+1
    · subst i
      exact ⟨(t.positive _ v a).1, rfl⟩
    obtain ⟨s, eq⟩ := ih (by omega) (by omega)
    obtain ⟨s', eq'⟩ := t.step k j v hi s b
    exact ⟨s', eq.trans eq'⟩

-- Crucially, the span used here is that of *one* record at the cut.
def present (c : Nat) (v : V) : Prop :=
  t.support c v ∧ (t.span c v).1 ≤ c ∧ c < (t.span c v).2

theorem crossed {i j c : Nat} {v : V} (a : t.asks i v) (b : t.asks j v)
    (l : i ≤ c) (r : c < j) : present t c v := by
  obtain ⟨s, eq⟩ := carry t a b c l (by omega)
  have endEq := (carry t a b j (by omega) (Nat.le_refl j)).2
  have q := (t.positive i v a).2.1
  have p := (t.positive j v b).2.2
  rw [← endEq] at p
  rw [eq] at q p
  exact ⟨s, by omega, by omega⟩

-- Every lane with one early and one late triple has an internal split.
theorem split (time : Nat → Nat) (n c : Nat)
    (e : ∃ i, i ≤ n ∧ time i ≤ c) (l : ∃ i, i ≤ n ∧ c < time i) :
    ∃ k, k < n ∧ ((time k ≤ c ∧ c < time (k+1)) ∨
                 (time (k+1) ≤ c ∧ c < time k)) := by
  apply Classical.byContradiction
  intro h
  have same : ∀ i, i ≤ n → (time i ≤ c ↔ time 0 ≤ c) := by
    intro i
    induction i with
    | zero => exact fun _ => Iff.rfl
    | succ k ih =>
      intro small
      have neq : ¬ ((time k ≤ c ∧ c < time (k+1)) ∨ (time (k+1) ≤ c ∧ c < time k)) := by
        exact fun bad => h ⟨k, small, bad⟩
      specialize ih (by omega)
      omega
  obtain ⟨i, hi, a⟩ := e
  obtain ⟨j, hj, b⟩ := l
  exact Nat.not_le.mpr b ((same j hj).mpr ((same i hi).mp a))

-- For each selected lane use positions 0,...,n for triples and
-- 0,...,n-1 for intervening vertices. v l k is the latter's label.
-- The first-sample cut bound applies to any selection of distinct labels.
theorem lanes {L : Type} (time : L → Nat → Nat) (v : L → Nat → V)
    (w : L → Nat) (n c C : Nat) (ls : List L) (distinct : ls.Nodup)
    (endpoints : ∀ l k, k < n → t.asks (time l k) (v l k) ∧
                                  t.asks (time l (k+1)) (v l k))
    (early : ∀ l, ∃ i, i ≤ n ∧ time l i ≤ c)
    (late : ∀ l, ∃ i, i ≤ n ∧ c < time l i)
    (wt : V → Nat)
    (tag : ∀ l m j k, v l j = v m k → l = m)
    (weight : ∀ l k, wt (v l k) = w l)
    (cap : ∀ (ys : List V), ys.Nodup → (∀ y ∈ ys, present t c y) →
             (ys.map wt).sum ≤ C) :
    (ls.map w).sum ≤ C := by
  have each : ∀ l, ∃ k, k < n ∧ present t c (v l k) := by
    intro l
    obtain ⟨k, hk, cut⟩ := split (time l) n c (early l) (late l)
    obtain ⟨a,b⟩ := endpoints l k hk
    refine ⟨k, hk, ?_⟩
    rcases cut with p | p
    · exact crossed t a b p.1 p.2
    · exact crossed t b a p.1 p.2
  let f := fun l => v l (each l).choose
  have nodup : (ls.map f).Nodup := by
    suffices ∀ ms : List L, ms.Nodup → (ms.map f).Nodup from this ls distinct
    intro ms
    induction ms with
    | nil => simp
    | cons l ms ih =>
      rw [List.nodup_cons, List.map_cons, List.nodup_cons]
      rintro ⟨no, nd⟩
      refine ⟨?_, ih nd⟩
      intro mem
      obtain ⟨m, hm, eq⟩ := List.mem_map.mp mem
      exact no ((tag m l _ _ eq) ▸ hm)
  have small := cap (ls.map f) nodup (by
    intro y hy
    obtain ⟨l, _, rfl⟩ := List.mem_map.mp hy
    exact (each l).choose_spec.2)
  have eq : wt ∘ f = w := funext (fun l => weight l _)
  rwa [List.map_map, eq] at small

#print axioms carry
#print axioms crossed
#print axioms split
#print axioms lanes
end Timeline
