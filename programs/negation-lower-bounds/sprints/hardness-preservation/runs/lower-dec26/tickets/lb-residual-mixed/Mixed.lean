import Std.Tactic

/- Marked proofs for clean subtrees. A proof using a designated leaf
   has a mark. At a majority with a true upper bit, any marked child
   belongs to some passing pair because its upper bit is also true. -/
namespace Mixed

variable {α : Type}

def maj (a b c : Bool) := (a && b) || (a && c) || (b && c)

def step (a b c : Nat) := a + b + c - 1

structure Test (α : Type) where
  base : Nat
  joint : Nat
  upper : α → Bool
  mark : α → Bool

def parent (a b c : Test α) : Test α where
  base := step a.base b.base c.base
  joint := step a.joint b.joint c.joint
  upper i := maj (a.upper i) (b.upper i) (c.upper i)
  mark i := maj (a.upper i) (b.upper i) (c.upper i) &&
    (a.mark i || b.mark i || c.mark i)

def count (a : Test α) : List α → Nat
  | [] => 0
  | i :: is => (a.mark i).toNat + count a is

/-- An upper proof either uses a designated leaf or has a positive base. -/
def valid (a : Test α) (is : List α) :=
  (∀ i, a.mark i = true → a.upper i = true) ∧
  (∀ i, (a.upper i).toNat ≤ a.base + (a.mark i).toNat) ∧
  a.base + count a is ≤ a.joint

theorem pair (x y z : Bool) :
    2 * (maj x y z).toNat ≤ x.toNat + y.toNat + z.toNat := by
  cases x <;> cases y <;> cases z <;> decide

theorem counted (x y z t : Bool) :
    (t && (x || y || z)).toNat ≤ x.toNat + y.toNat + z.toNat := by
  cases x <;> cases y <;> cases z <;> cases t <;> decide

theorem bands (a b c : Test α) (is : List α)
    (ha : ∀ i, (a.upper i).toNat ≤ a.base + (a.mark i).toNat)
    (hb : ∀ i, (b.upper i).toNat ≤ b.base + (b.mark i).toNat)
    (hc : ∀ i, (c.upper i).toNat ≤ c.base + (c.mark i).toNat) :
    count (parent a b c) is ≤ count a is + count b is + count c is ∧
    (a.base + b.base + c.base = 0 →
      2 * count (parent a b c) is ≤ count a is + count b is + count c is) := by
  induction is with
  | nil => simp [count]
  | cons i is ih =>
    let p := maj (a.upper i) (b.upper i) (c.upper i)
    have one : ((parent a b c).mark i).toNat ≤
        (a.mark i).toNat + (b.mark i).toNat + (c.mark i).toNat :=
      counted _ _ _ p
    simp only [count]
    constructor
    · omega
    · intro low
      have two := pair (a.upper i) (b.upper i) (c.upper i)
      have sub : ((parent a b c).mark i).toNat ≤
          (maj (a.upper i) (b.upper i) (c.upper i)).toNat := by
        simp only [parent]
        cases maj (a.upper i) (b.upper i) (c.upper i) <;> simp
        exact Bool.toNat_le _
      specialize ha i
      specialize hb i
      specialize hc i
      omega

theorem combine (a b c : Test α) (is : List α)
    (va : valid a is) (vb : valid b is) (vc : valid c is) :
    valid (parent a b c) is := by
  obtain ⟨_, ha, ca⟩ := va
  obtain ⟨_, hb, cb⟩ := vb
  obtain ⟨_, hc, cc⟩ := vc
  refine ⟨?_, ?_, ?_⟩
  · intro i h
    exact (Bool.and_eq_true _ _ |>.mp h).1
  · intro i
    specialize ha i
    specialize hb i
    specialize hc i
    have both := pair (a.upper i) (b.upper i) (c.upper i)
    simp only [parent, step]
    cases h : maj (a.upper i) (b.upper i) (c.upper i) with
    | false => simp
    | true =>
      rw [h] at both
      cases e : a.mark i || b.mark i || c.mark i with
      | true => simp
      | false =>
        simp at e
        simp [e.1.1] at ha
        simp [e.1.2] at hb
        simp [e.2] at hc
        simp at both ⊢
        omega
  · have h := bands a b c is ha hb hc
    change step _ _ _ + count (parent a b c) is ≤ step _ _ _
    unfold step
    by_cases z : a.base + b.base + c.base = 0 <;> omega

/- A true actual proof without a mark persists if its unmarked
   true children persist. No comparability of the two probes is assumed. -/
def carries (hi mark pos neg : Bool) :=
  (pos = true → hi = true) ∧ (mark = false → pos = true → neg = true)

theorem majMono {a b c x y z : Bool}
    (ha : a = true → x = true) (hb : b = true → y = true)
    (hc : c = true → z = true) (yes : maj a b c = true) :
    maj x y z = true := by
  simp only [maj, Bool.and_eq_true, Bool.or_eq_true] at yes ⊢
  rcases yes with (⟨p,q⟩ | ⟨p,q⟩) | ⟨p,q⟩
  · exact Or.inl (Or.inl ⟨ha p,hb q⟩)
  · exact Or.inl (Or.inr ⟨ha p,hc q⟩)
  · exact Or.inr ⟨hb p,hc q⟩

theorem carry (u v w i j k x y z x' y' z' : Bool)
    (a : carries u i x x') (b : carries v j y y') (c : carries w k z z') :
    carries (maj u v w) (maj u v w && (i || j || k)) (maj x y z) (maj x' y' z') := by
  have hi := majMono a.1 b.1 c.1
  refine ⟨hi, ?_⟩
  intro no yes
  simp [hi yes] at no
  exact majMono (a.2 no.1.1) (b.2 no.1.2) (c.2 no.2) yes

/- In a triangle, a losing pin costs at most two of the three triples.
   Forcing a common constant answer must meet all three triples. -/
theorem pins (x y z a b c : Bool)
    (h₀ : (x || a || b) = true) (h₁ : (y || b || c) = true)
    (h₂ : (z || c || a) = true) :
    2 ≤ x.toNat + y.toNat + z.toNat + a.toNat + b.toNat + c.toNat := by
  revert h₀ h₁ h₂
  cases x <;> cases y <;> cases z <;> cases a <;> cases b <;> cases c <;> decide

theorem tags (a₀ b₀ a₁ b₁ a₂ b₂ : Bool)
    (h₀ : (a₀ && b₀) = false) (h₁ : (a₁ && b₁) = false)
    (h₂ : (a₂ && b₂) = false) :
    (a₀ && b₁).toNat + (a₁ && b₂).toNat + (a₂ && b₀).toNat ≤ 1 := by
  revert h₀ h₁ h₂
  cases a₀ <;> cases b₀ <;> cases a₁ <;> cases b₁ <;> cases a₂ <;> cases b₂ <;> decide

/-- Local score increment propagates from one passing child if a second passes. -/
theorem propagate (x y z a b c : Nat)
    (one : x < a) (two : y ≤ b) (active : 1 ≤ b) (three : z ≤ c) :
    step x y z < step a b c := by unfold step; omega

#print axioms combine
#print axioms carry
#print axioms pins
#print axioms tags
#print axioms propagate
end Mixed
