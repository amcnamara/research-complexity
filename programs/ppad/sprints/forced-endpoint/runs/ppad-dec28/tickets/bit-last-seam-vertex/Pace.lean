import Mathlib.Data.Int.Basic

namespace SeamPace

def u (d : ℤ) := 2*(d/6)+min 2 ((d%6+1)/2)
def v (d : ℤ) := 4*(d/6)+(d%6+1)/2
def ref (a d y : ℤ) :=
  max (max (-y) (y-4*a)) (min (y-2*a-1+u d) (4*a-y-v d))

theorem drift (d : ℤ) :
    u (d+1)-u d = (if d%6 = 0 ∨ d%6 = 2 then 1 else 0) ∧
    v (d+1)-v d = (if d%2 = 0 ∨ d%6 = 5 then 1 else 0) := by
  unfold u v
  split_ifs <;> omega

theorem room (a T d y : ℤ) (_ha : 288 ≤ a) (ht : T = (a-20)/5)
    (hd : 0 ≤ d ∧ d ≤ 6*T+11) (hy : 0 ≤ y ∧ y ≤ 4*a) :
    -(2*a-1-d)+3 ≤ ref a d y ∧ ref a d y ≤ 2*a-1-d-3 := by
  unfold ref u v
  omega

theorem raw (a T d y : ℤ) (ha : 288 ≤ a) (ht : T = (a-20)/5)
    (hd : 0 ≤ d ∧ d ≤ 6*T+11) :
    (0 ≤ y → y ≤ 3*T+2 → ref a d y = -y) ∧
    (a+3-d/6 ≤ y → y ≤ 3*a-3-d/2 → ref a d y = y-2*a-1+u d) ∧
    (3*a+1-d/2 ≤ y → y ≤ 4*a-8-d → ref a d y = 4*a-y-v d) := by
  unfold ref u v
  constructor
  · omega
  constructor <;> omega

-- Regular unit rises, with a compulsory stay or fall on certain layers.
def move (s t δ p : ℤ) : Prop :=
  (p = 0 ∧ δ+s ≤ 2 ∧ δ+1 ≤ t) ∨
  (p = 1 ∧ t ≤ δ+1 ∧ 2 ≤ δ+s ∧ t ≤ δ+s)

theorem movement (d p : ℤ) (hp : 0 ≤ p ∧ p ≤ 1) :
    (d%6 = 4 → p = 0) → move (1+d%2) (2-d%2) (u (d+1)-u d) p := by
  intro h
  rw [(drift d).1]
  unfold move
  split_ifs <;> omega

theorem movementUp (d p : ℤ) (hp : 0 ≤ p ∧ p ≤ 1) :
    (d%6 = 5 → p = 1) → move (1+d%2) (2-d%2) (v (d+1)-v d) p := by
  intro h
  rw [(drift d).2]
  unfold move
  split_ifs <;> omega

theorem bands (a T t D d : ℤ) (ha : 288 ≤ a) (ht : T = (a-20)/5)
    (hs : 2 ≤ t ∧ t ≤ T) (hc : D = 6*t ∨ D = 6*t+3)
    (hd : 0 ≤ d ∧ d ≤ D+8) :
    let j := 3*a+6-t
    3*a+2-d/2 ≤ j+D-d ∧ j+D-d ≤ 4*a-9-d ∧
    3*a+2-d/2 ≤ j+t-d/6 ∧
    a+4-d/6 ≤ 3*a-4-d/2 ∧
    3*T-19 < 2*a-7-d/2+d/6 := by omega

theorem front (t D : ℤ) (hc : D = 6*t ∨ D = 6*t+3) :
    (D = 6*t → u (D+8)-u D ≥ 3) ∧ v (D+8)-v D ≥ 3 ∧
    u (D+8)-u D ≤ 5 ∧ v (D+8)-v D ≤ 5 ∧
    u (D+11)-u (D+8) = 1 ∧ v (D+11)-v (D+8) = 2 ∧
    u (D+14)-u (D+8) = 2 ∧ v (D+14)-v (D+8) = 4 := by
  unfold u v
  omega

theorem spacing (a b m d e : ℤ)
    (hx : 6*a < d ∧ d < 6*a+8)
    (hy : 6*b < e ∧ e < 6*b+8)
    (hm : 1 ≤ m ∧ e-d < m) :
    b-a+1 ≤ (m-1)/6+2 := by omega

theorem capacity (T k r : ℤ) (big : 53 ≤ T)
    (small : k < 3*T-19)
    (order : 3*(T-1) - r/3 - 2*(r/5) ≤ k) :
    (3*T-19)+22 ≤ r+1+k ∧ 0 < 3*T-19 := by omega

def plus (A R P N r x y : ℤ) :=
  max (max (A+r) R) (min (P+x) (N+r-y))
def minus (A R P N r x y : ℤ) :=
  max (max A (R-r)) (min (P-r+x) (N-y))

theorem lowOverlap (A R P N r x y : ℤ)
    (h : max (max A R) (min P N) < plus A R P N r x y) :
    max (max A R) (min P N)+3 ≤ plus A R P N (r+6) (x+2) (y+4) := by
  unfold plus at *
  omega

theorem highOverlap (A R P N r x y : ℤ)
    (h : minus A R P N r x y < max (max A R) (min P N)) :
    minus A R P N (r+3) (x+1) (y+2) ≤ max A (max (max A R) (min P N)-3) := by
  unfold minus at *
  omega

theorem finish (K g u b c paid saved k r more L extra : ℤ)
    (trigger : K ≤ u+(1-extra)+L)
    (loss : L ≤ b+extra-paid+22)
    (supply : g+22 ≤ r+1+k) (order : k = paid+saved)
    (budget : u+b+c+1+more ≤ K+g-1) :
    1 ≤ r+1-(c-saved)-more := by omega

#print axioms lowOverlap
#print axioms highOverlap
#print axioms finish
#print axioms drift
#print axioms room
#print axioms raw
#print axioms movement
#print axioms movementUp
#print axioms bands
#print axioms front
#print axioms spacing
#print axioms capacity
end SeamPace
