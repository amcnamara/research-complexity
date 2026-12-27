import Std

/- Fixed exceptional values, applied on either side. -/
namespace TotalPatterns

variable {X W Z : Type} (rawLE : X → X → Prop)
  (wLE : W → W → Prop) (zLE : Z → Z → Prop)
  (w : X → W) (z : X → Z) (f : W → Z → Prop)

def lower (p : Z) (x : X) := zLE p (z x) ∧ f (w x) p
def upper (p : Z) (x : X) := (¬ zLE (z x) p) ∨ f (w x) p

theorem safe (ord : ∀ a p q, zLE p q → f a p → f a q)
    (x : X) (p : Z) :
    (lower zLE w z f p x → f (w x) (z x)) ∧
    (f (w x) (z x) → upper zLE w z f p x) := by
  constructor
  · exact fun h => ord _ _ _ h.1 h.2
  intro h
  by_cases le : zLE (z x) p
  · exact Or.inr (ord _ _ _ le h)
  exact Or.inl le

theorem positive (tr : ∀ a b c, zLE a b → zLE b c → zLE a c)
    (pos : ∀ a b p, wLE a b → f a p → f b p)
    (mw : ∀ x y, rawLE x y → wLE (w x) (w y))
    (mz : ∀ x y, rawLE x y → zLE (z x) (z y))
    (x y : X) (le : rawLE x y) (p : Z) :
    (lower zLE w z f p x → lower zLE w z f p y) ∧
    (upper zLE w z f p x → upper zLE w z f p y) := by
  constructor
  · exact fun h => ⟨tr _ _ _ h.1 (mz _ _ le), pos _ _ _ (mw _ _ le) h.2⟩
  rintro (neg | yes)
  · exact .inl (fun h => neg (tr _ _ _ (mz _ _ le) h))
  exact .inr (pos _ _ _ (mw _ _ le) yes)

variable {B : Type} (miss : X → B → Bool)

def residual : List X → List B → List X
  | s, [] => s
  | s, b :: t => residual (s.filter (fun x => miss x b)) t

theorem shrinking (p q : Nat) (legal : List X → Prop)
    (closed : ∀ s b, legal s → legal (s.filter (fun x => miss x b)))
    (move : ∀ s : List X, legal s → s ≠ [] → ∃ b,
      (s.filter (fun x => miss x b)).length * q ≤ s.length * p)
    (t : Nat) (s : List X) (ok : legal s) :
    ∃ bs, bs.length ≤ t ∧ (residual miss s bs).length * q^t ≤ s.length * p^t := by
  induction t generalizing s with
  | zero => exact ⟨[],by simp,by simp [residual]⟩
  | succ t ih =>
    by_cases empty : s = []
    · exact ⟨[],by simp,by simp [empty,residual]⟩
    obtain ⟨b,hb⟩ := move s ok empty
    let tail := s.filter (fun x => miss x b)
    obtain ⟨bs,len,price⟩ := ih tail (closed s b ok)
    refine ⟨b::bs,Nat.succ_le_succ len,?_⟩
    rw [residual,Nat.pow_succ,Nat.pow_succ]
    calc
      _ = (residual miss tail bs).length * q^t * q := (Nat.mul_assoc _ _ _).symm
      _ ≤ tail.length * p^t * q := Nat.mul_le_mul_right q price
      _ = tail.length * q * p^t := by ac_rfl
      _ ≤ s.length * p * p^t := Nat.mul_le_mul_right _ hb
      _ = s.length * (p^t * p) := by ac_rfl

theorem hit (s : List X) (bs : List B) (done : residual miss s bs = [])
    (x : X) (mem : x ∈ s) : ∃ b ∈ bs, miss x b = false := by
  induction bs generalizing s with
  | nil =>
    rw [residual] at done
    simp [done] at mem
  | cons b t ih =>
    cases e : miss x b with
    | false => exact ⟨b,by simp,e⟩
    | true =>
      rw [residual] at done
      obtain ⟨c,ct,h⟩ := ih _ done (List.mem_filter.mpr ⟨mem,e⟩)
      exact ⟨c,by simp [ct],h⟩

theorem recoverOr (goal : Prop) (a b z : B → Prop)
    (sandwich : ∀ i, (a i → z i) ∧ (z i → b i))
    (safeSide : ∀ i, b i → goal) (covered : goal → ∃ i, a i) :
    (∃ i, z i) ↔ goal := by
  constructor
  · rintro ⟨i,yes⟩
    exact safeSide i ((sandwich i).2 yes)
  intro yes
  obtain ⟨i,h⟩ := covered yes
  exact ⟨i,(sandwich i).1 h⟩

theorem recoverAnd (goal : Prop) (a b z : B → Prop)
    (sandwich : ∀ i, (a i → z i) ∧ (z i → b i))
    (safeSide : ∀ i, goal → a i) (covered : ¬goal → ∃ i, ¬b i) :
    (∀ i, z i) ↔ goal := by
  constructor
  · intro yes
    apply Classical.byContradiction
    intro no
    obtain ⟨i,h⟩ := covered no
    exact h ((sandwich i).2 (yes i))
  exact fun yes i => (sandwich i).1 (safeSide i yes)

#print axioms safe
#print axioms positive
#print axioms shrinking
#print axioms hit
#print axioms recoverOr
#print axioms recoverAnd
end TotalPatterns
