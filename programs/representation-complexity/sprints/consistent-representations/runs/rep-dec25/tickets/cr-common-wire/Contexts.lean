import Std

/-!
The history on a supported word, the pivotal replacement, and composition
of existential answers at a product in transfer.md. Predicates denote bits.
The charged circuit construction, parse grammar and size bounds are on paper.
-/

namespace CommonWire

section History
variable {X : Type} {n : Nat}
abbrev Word (n : Nat) := Fin n → Prop

-- s is a subword of x. Only the consequence of this order for the
-- positive gates g is used. The two histories can differ after position i.
theorem recover (g : Fin n → X → Word n → Prop) (s x : X)
    (v u t : Word n)
    (positive : ∀ i (a b : Word n), (∀ j : Fin n, j < i → a j → b j) →
      g i s a → g i x b)
    (depends : ∀ i (a b : Word n), (∀ j : Fin n, j < i → a j → b j) →
      g i s a → g i s b)
    (small : ∀ i, v i ↔ ¬g i s v)
    (large : ∀ i, u i ↔ ¬g i x u)
    (enabled : ∀ i, t i → u i)
    (factor : ∀ i, t i ∨ g i s t) :
    t = u ∧ v = u := by
  have eq : t = u := by
    funext i
    apply propext
    refine ⟨enabled i, fun hu => ?_⟩
    rcases factor i with ht | hg
    · exact ht
    · exact False.elim ((large i).mp hu
        (positive i t u (fun j _ => enabled j) hg))
  subst t
  have hist (k : Nat) : ∀ i : Fin n, i.val < k → (v i ↔ u i) := by
    induction k with
    | zero => intro i hi; omega
    | succ k ih =>
      intro i hi
      have prev (j : Fin n) (hji : j < i) : v j ↔ u j := ih j (by omega)
      constructor
      · intro hv
        rcases factor i with hu | hg
        · exact hu
        · exact False.elim ((small i).mp hv
            (depends i u v (fun j hj => (prev j hj).mpr) hg))
      · intro hu
        exact (small i).mpr (fun hg => (large i).mp hu
          (positive i v u (fun j hj => (prev j hj).mp) hg))
  exact ⟨rfl, funext (fun i => propext (hist n i i.isLt))⟩

end History

section Replacement
variable {X : Type}

-- The sound proof language may omit some non-pivotal proofs.
theorem replace (A D G J : X → Prop) (x : X)
    (sound : J x → A x ∨ (D x ∧ ¬G x))
    (pivotal : ¬A x → D x → ¬G x → J x) :
    (A x ∨ (D x ∧ J x)) ↔ (A x ∨ (D x ∧ ¬G x)) := by
  constructor
  · rintro (a | ⟨_, j⟩)
    · exact Or.inl a
    · exact sound j
  · rintro (a | ⟨d, g⟩)
    · exact Or.inl a
    · by_cases a : A x
      · exact Or.inl a
      · exact Or.inr ⟨d, pivotal a d g⟩

end Replacement

section Tables
variable {P Q I J C : Type}

-- Evaluate an arbitrary actual column by its expansion into stored probes.
theorem query (onP : P → Prop) (col : C → P → Prop)
    (chosen : I → C) (use : C → I → Prop)
    (decomp : ∀ c p, col c p ↔ ∃ i, use c i ∧ col (chosen i) p)
    (c : C) :
    (∃ p, onP p ∧ col c p) ↔
      ∃ i, use c i ∧ ∃ p, onP p ∧ col (chosen i) p := by
  constructor
  · rintro ⟨p, hp, hc⟩
    obtain ⟨i, hi, hci⟩ := (decomp c p).mp hc
    exact ⟨i, hi, p, hp, hci⟩
  · rintro ⟨i, hi, p, hp, hci⟩
    exact ⟨p, hp, (decomp c p).mpr ⟨i, hi, hci⟩⟩

-- R is a fixed parent context, with both child slots unfilled.
-- A left representative need not itself be enabled.
theorem mixed (onP : P → Prop) (onQ : Q → Prop) (R : P → Q → Prop)
    (rep : I → P) (active : I → Prop)
    (rows : ∀ q, (∃ p, onP p ∧ R p q) ↔ ∃ i, active i ∧ R (rep i) q)
    (reply : I → Prop)
    (right : ∀ i, reply i ↔ ∃ q, onQ q ∧ R (rep i) q) :
    (∃ p q, onP p ∧ onQ q ∧ R p q) ↔ ∃ i, active i ∧ reply i := by
  constructor
  · rintro ⟨p, q, hp, hq, yes⟩
    obtain ⟨i, hi, r⟩ := (rows q).mp ⟨p, hp, yes⟩
    exact ⟨i, hi, (right i).mpr ⟨q, hq, r⟩⟩
  · rintro ⟨i, hi, hr⟩
    obtain ⟨q, hq, r⟩ := (right i).mp hr
    obtain ⟨p, hp, yes⟩ := (rows q).mpr ⟨i, hi, r⟩
    exact ⟨p, q, hp, hq, yes⟩

theorem twoRows (onP : P → Prop) (onQ : Q → Prop) (R : P → Q → Prop)
    (l : I → P) (r : J → Q) (a : I → Prop) (b : J → Prop)
    (lhs : ∀ q, (∃ p, onP p ∧ R p q) ↔ ∃ i, a i ∧ R (l i) q)
    (rhs : ∀ p, (∃ q, onQ q ∧ R p q) ↔ ∃ j, b j ∧ R p (r j)) :
    (∃ p q, onP p ∧ onQ q ∧ R p q) ↔
      ∃ i, a i ∧ ∃ j, b j ∧ R (l i) (r j) :=
  mixed onP onQ R l a lhs _ (fun i => (rhs (l i)).symm)

theorem grid (onP : P → Prop) (onQ : Q → Prop) (R : P → Q → Prop)
    (l : I → P → Prop) (r : J → Q → Prop) (use : I → J → Prop)
    (cover : ∀ p q, R p q ↔ ∃ i j, use i j ∧ l i p ∧ r j q) :
    (∃ p q, onP p ∧ onQ q ∧ R p q) ↔
      ∃ i j, use i j ∧ (∃ p, onP p ∧ l i p) ∧ (∃ q, onQ q ∧ r j q) := by
  constructor
  · rintro ⟨p, q, hp, hq, yes⟩
    obtain ⟨i, j, h, left, right⟩ := (cover p q).mp yes
    exact ⟨i, j, h, ⟨p, hp, left⟩, q, hq, right⟩
  · rintro ⟨i, j, h, ⟨p, hp, left⟩, q, hq, right⟩
    exact ⟨p, q, hp, hq, (cover p q).mpr ⟨i, j, h, left, right⟩⟩

-- A bit per actual context generator says whether some enabled row hits it.
-- Different tested bits can be witnessed by different enabled proofs.
def covered (R : P → C → Prop) (onP : P → Prop) (test : J → C) (r : P) :=
  ∀ j, R r (test j) → ∃ p, onP p ∧ R p (test j)

theorem changeView (R : P → C → Prop) (onP : P → Prop)
    (rep : I → P) (test : J → C)
    (genRows : ∀ p c, R p c →
      ∃ i, R (rep i) c ∧ ∀ d, R (rep i) d → R p d)
    (genCols : ∀ p c, R p c →
      ∃ j, R p (test j) ∧ ∀ q, R q (test j) → R q c) (c : C) :
    (∃ p, onP p ∧ R p c) ↔
      ∃ i, covered R onP test (rep i) ∧ R (rep i) c := by
  constructor
  · rintro ⟨p, hp, h⟩
    obtain ⟨i, hi, le⟩ := genRows p c h
    exact ⟨i, fun j hj => ⟨p, hp, le (test j) hj⟩, hi⟩
  · rintro ⟨i, active, hi⟩
    obtain ⟨j, hj, le⟩ := genCols (rep i) c hi
    obtain ⟨p, hp, h⟩ := active j hj
    exact ⟨p, hp, le p h⟩

-- A context separating one row from all smaller ones supplies a single
-- distinguishing probe, even if that context was not chosen as a probe.
theorem privateProbe (R : P → C → Prop) (test : J → C) (p : P)
    (smaller : P → Prop)
    (genCols : ∀ q c, R q c →
      ∃ j, R q (test j) ∧ ∀ a, R a (test j) → R a c)
    (prime : ∃ c, R p c ∧ ∀ q, smaller q → ¬ R q c) :
    ∃ j, R p (test j) ∧ ∀ q, smaller q → ¬ R q (test j) := by
  obtain ⟨c, h, sep⟩ := prime
  obtain ⟨j, hj, le⟩ := genCols p c h
  exact ⟨j, hj, fun q hq hit => sep q hq (le q hit)⟩

end Tables

#print axioms recover
#print axioms replace
#print axioms query
#print axioms mixed
#print axioms twoRows
#print axioms grid
#print axioms changeView
#print axioms privateProbe

end CommonWire
