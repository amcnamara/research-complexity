import Std

namespace Hold

-- Time k on a clock has a one in position j exactly when j ≤ k.
def tick (j k : Nat) := decide (j ≤ k)

structure Guard where
  a : Bool
  v : Bool
  g : Bool
  u : Bool
  deriving DecidableEq

-- e, o, l stand for t_(b-1), t_b and t'_(b+2). The last expression
-- is also t_(b+1) on a clock step. x and y are the two literal values.
def rows (e o l x y : Bool) (p q : Guard) : Prop :=
  q.a = (o && !p.u) ∧ p.v = q.a ∧ q.g = (p.v && x) ∧ p.u = (q.g && !y) ∧
  q.v = e ∧ p.a = l ∧ q.u = false ∧ p.g = (l && y)

def register (a v value : Bool) : Guard := ⟨a,v,a && value,false⟩

theorem resolve (e o l x y : Bool) (p q : Guard) :
    rows e o l x y p q ↔
    (o = true → x = true → y = true) ∧
    p = register l o y ∧ q = register o e x := by
  constructor
  · rintro ⟨a,v,g,u,v',a',u',g'⟩
    rw [g, v, a] at u
    have core : (o = true → x = true → y = true) ∧ p.u = false := by
      generalize p.u = b at u ⊢
      revert u
      cases o <;> cases x <;> cases y <;> cases b <;> decide
    clear u
    rw [core.2] at a
    simp only [Bool.not_false, Bool.and_true] at a
    rw [a] at v
    rw [v] at g
    refine ⟨core.1, ?_, ?_⟩
    · cases p
      simp_all [register]
    · cases q
      simp_all [register]
  · rintro ⟨h,rfl,rfl⟩
    cases o <;> cases x <;> cases y <;> simp_all [rows, register]

-- Include one coordinate of the dedicated predecessor block. Every
-- offset has identical equations for that coordinate.
structure State where
  data : Bool
  copy : Bool
  pos : Guard
  neg : Guard
  deriving DecidableEq

def joint (e o l z : Bool) (p q : State) : Prop :=
  q.data = (e && z) ∧ p.data = q.copy ∧
  q.copy = (o && p.data) ∧ p.copy = (l && q.data) ∧
  rows e o l p.data q.data p.pos q.pos ∧
  rows e o l (!p.data) (!q.data) p.neg q.neg

def profile (o l z : Bool) : State :=
  ⟨o && z, l && z, register l o z, register l o (!z)⟩

/-- Given the observed head bit, the entire two-sided extension is
unique. This also checks existence and matching of successive steps. -/
theorem transition (e o l z : Bool) (eo : o = true → e = true)
    (ol : l = true → o = true) (p q : State) :
    joint e o l z p q ↔ p = profile o l z ∧ q = profile e o z := by
  unfold joint
  rw [resolve, resolve]
  constructor
  · rintro ⟨y,x,w',w,⟨force,a,b⟩,⟨opp,c,d⟩⟩
    have dx : p.data = (o && z) := by
      rw [← x] at w'
      rw [y] at force opp
      generalize p.data = t at force opp w' ⊢
      revert force opp w' eo
      cases o <;> cases e <;> cases t <;> cases z <;> decide
    rw [y] at a c w
    rw [dx] at b d w'
    have tail : p = profile o l z := by
      cases p
      cases o <;> cases e <;> cases l <;> simp_all [profile,register]
    have head : q = profile e o z := by
      cases q
      cases o <;> cases e <;> simp_all [profile,register]
    exact ⟨tail,head⟩
  · rintro ⟨rfl,rfl⟩
    cases e <;> cases o <;> cases l <;> cases z <;> simp_all [profile,register]

def atTime (b k : Nat) (z : Bool) := profile (tick b k) (tick (b+1) k) z

theorem consecutive (b k : Nat) (hb : 1 ≤ b) (z : Bool) (p q : State) :
    joint (tick (b-1) k) (tick b k) (tick (b+2) (k+1)) z p q ↔
    p = atTime b k z ∧ q = atTime b (k+1) z := by
  have e : tick b (k+1) = tick (b-1) k := by simp [tick]; omega
  have o : tick (b+1) (k+1) = tick b k := by simp [tick]
  have l : tick (b+2) (k+1) = tick (b+1) k := by simp [tick]
  unfold atTime
  rw [e, o, l]
  apply transition <;> simp [tick] <;> omega

theorem initial (b : Nat) (hb : 1 ≤ b) (z : Bool) :
    atTime b 0 z = ⟨false,false,⟨false,false,false,false⟩,⟨false,false,false,false⟩⟩ := by
  simp [atTime, profile, tick, register, show b ≠ 0 by omega]

#print axioms resolve
#print axioms transition
#print axioms consecutive
#print axioms initial

end Hold
