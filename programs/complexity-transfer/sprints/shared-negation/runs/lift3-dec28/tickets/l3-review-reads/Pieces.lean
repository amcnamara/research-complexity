import Mathlib.Data.Nat.Basic

/-! A proof can be cut from the leaves upward. Lists below run from
    the output toward earlier cuts. No hole addresses are compared. -/
namespace ReadReview

variable {W X : Type}

structure Piece (W : Type) where
  wire : W
  raw : List W

/-- E gives the value of each physical wire on a mask. An OR with a
    chosen child can use the true constant for its second premise. -/
inductive Proof (E : X → W → Prop) : W → List W → Prop
  | leaf (w : W) : Proof E w [w]
  | join {u v w : W} {a b : List W} (left : Proof E u a) (right : Proof E v b)
      (gate : ∀ x, E x u → E x v → E x w) : Proof E w (a ++ b)

def high (E : X → W → Prop) (x : X) (ps : List (Piece W)) : Prop :=
  ∀ p ∈ ps, E x p.wire

def cert (E : X → W → Prop) (w : W) (xs : List W) (ps : List (Piece W)) : Prop :=
  ∀ x, (∀ u ∈ xs, E x u) → high E x ps → E x w

def chain (E : X → W → Prop) : List (Piece W) → Prop
  | [] => True
  | p :: ps => cert E p.wire p.raw ps ∧ chain E ps

def mass (f : W → Bool) : List (Piece W) → ℕ
  | [] => 0
  | p :: ps => p.raw.countP f + mass f ps

def bounded (m : W → Bool) (t : ℕ) (ps : List (Piece W)) : Prop :=
  ∀ p ∈ ps, t ≤ p.raw.countP m ∧ p.raw.countP m < 2*t

variable {E : X → W → Prop} {m : W → Bool} {t : ℕ}

private theorem appendChain {a b : List (Piece W)} (ha : chain E a)
    (hb : chain E b) : chain E (a ++ b) := by
  induction a with
  | nil => exact hb
  | cons p ps ih =>
    obtain ⟨first, tail⟩ := ha
    refine ⟨?_, ih tail⟩
    intro x raw earlier
    exact first x raw (fun q hq => earlier q (List.mem_append.mpr (.inl hq)))

private theorem appendMass (a b : List (Piece W)) (f : W → Bool) :
    mass f (a ++ b) = mass f a + mass f b := by
  induction a with
  | nil => simp [mass]
  | cons p ps ih => simp [mass, ih, Nat.add_assoc]

/-- The remainder is the output piece. Every Boolean test on the
    original leaves has exactly the same sum over the resulting pieces. -/
theorem cut {w : W} {xs : List W} (proof : Proof E w xs) (mark : W → Bool)
    (t : ℕ) (ht : 2 ≤ t) :
    ∃ (rem : List W) (done : List (Piece W)),
      rem.countP mark < t ∧ bounded mark t done ∧ chain E (⟨w,rem⟩ :: done) ∧
      ∀ f, mass f (⟨w,rem⟩ :: done) = xs.countP f := by
  induction proof with
  | leaf u =>
    refine ⟨[u], [], lt_of_le_of_lt List.countP_le_length ht, ?_, ⟨?_, trivial⟩, ?_⟩
    · simp [bounded]
    · intro x h _
      exact h u (by simp)
    · intro f
      simp [mass]
  | @join u v w a b _ _ gate ih₁ ih₂ =>
    obtain ⟨l, ls, cl, bl, ⟨hl, ol⟩, ml⟩ := ih₁
    obtain ⟨r, rs, cr, br, ⟨hr, orr⟩, mr⟩ := ih₂
    have both : bounded mark t (ls ++ rs) := by
      intro p hp
      rcases List.mem_append.mp hp with h | h
      · exact bl p h
      · exact br p h
    have joined : chain E (⟨w, l ++ r⟩ :: (ls ++ rs)) := by
      refine ⟨?_, appendChain ol orr⟩
      intro x raw prev
      apply gate x
      · exact hl x (fun z h => raw z (List.mem_append.mpr (.inl h)))
          (fun p h => prev p (List.mem_append.mpr (.inl h)))
      · exact hr x (fun z h => raw z (List.mem_append.mpr (.inr h)))
          (fun p h => prev p (List.mem_append.mpr (.inr h)))
    have sums (f : W → Bool) :
        mass f (⟨w, l ++ r⟩ :: (ls ++ rs)) = (a ++ b).countP f := by
      have hl' := ml f
      have hr' := mr f
      simp only [mass, List.countP_append, appendMass] at hl' hr' ⊢
      omega
    by_cases small : (l ++ r).countP mark < t
    · exact ⟨l ++ r, ls ++ rs, small, both, joined, sums⟩
    · refine ⟨[], ⟨w,l ++ r⟩ :: (ls ++ rs), by simp only [List.countP_nil]; omega, ?_, ⟨?_, joined⟩, ?_⟩
      · intro p hp
        rcases List.mem_cons.mp hp with eq | h
        · subst p
          simp only [List.countP_append] at small ⊢
          omega
        · exact both p h
      · intro x _ prev
        exact prev ⟨w,l ++ r⟩ List.mem_cons_self
      · intro f
        rw [mass, sums]
        simp

theorem names {ps : List (Piece W)} {p : Piece W} (ht : 0 < t)
    (pieces : bounded m t ps) (total : mass m (p :: ps) ≤ 2 * (16*t)) :
    ps.length ≤ 32 := by
  have bill (qs : List (Piece W)) (ok : bounded m t qs) :
      t * qs.length ≤ mass m qs := by
    induction qs with
    | nil => simp [mass]
    | cons q qs ih =>
      have bound := (ok q List.mem_cons_self).1
      have other := ih (fun r hr => ok r (List.mem_cons_of_mem _ hr))
      rw [List.length_cons, Nat.mul_add, Nat.mul_one, mass]
      omega
  have used := bill ps pieces
  rw [mass] at total
  apply Nat.le_of_mul_le_mul_left _ ht
  omega

/-- At each list position at least one donor has all its raw leaves
    present. Roots must match, including repeated names at different positions. -/
inductive Mixed (E : X → W → Prop) (x : X) : List (Piece W) → List (Piece W) → Prop
  | nil : Mixed E x [] []
  | cons {p q : Piece W} {ps qs : List (Piece W)} (same : p.wire = q.wire)
      (available : (∀ u ∈ p.raw, E x u) ∨ (∀ u ∈ q.raw, E x u))
      (rest : Mixed E x ps qs) : Mixed E x (p :: ps) (q :: qs)

theorem splice {x : X} {ps qs : List (Piece W)} (ok : Mixed E x ps qs)
    (first : chain E ps) (second : chain E qs) : high E x ps ∧ high E x qs := by
  induction ok with
  | nil => simp [high]
  | @cons p q ps qs same available _ ih =>
    obtain ⟨hp, hps⟩ := first
    obtain ⟨hq, hqs⟩ := second
    obtain ⟨left, right⟩ := ih hps hqs
    have head : E x p.wire := by
      rcases available with h | h
      · exact hp x h left
      · rw [same]
        exact hq x h right
    have head' : E x q.wire := same ▸ head
    constructor
    · intro r hr
      rcases List.mem_cons.mp hr with eq | h
      · exact eq.symm ▸ head
      · exact left r h
    · intro r hr
      rcases List.mem_cons.mp hr with eq | h
      · exact eq.symm ▸ head'
      · exact right r h

#print axioms cut
#print axioms names
#print axioms splice
end ReadReview
