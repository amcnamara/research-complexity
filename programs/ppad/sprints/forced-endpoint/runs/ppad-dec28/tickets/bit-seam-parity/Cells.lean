import Mathlib.Data.Nat.Choose.Lucas

/- Odd entries in Pascal rectangles, used for both the Newton lift
   and a symmetric integer obstruction on the same vote cube. -/
namespace Seam

def Live (x y : ℕ) := (x+y).choose x % 2 = 1

lemma digit (n k : ℕ) :
    n.choose k % 2 = 1 ↔ k % 2 ≤ n % 2 ∧ (n/2).choose (k/2) % 2 = 1 := by
  have h := Choose.choose_modEq_choose_mod_mul_choose_div_nat (n := n) (k := k) (p := 2)
  unfold Nat.ModEq at h
  rw [h]
  have hn : n % 2 = 0 ∨ n % 2 = 1 := by omega
  have hk : k % 2 = 0 ∨ k % 2 = 1 := by omega
  rcases hn with hn|hn <;> rcases hk with hk|hk <;> rw [hn,hk] <;> simp

lemma halves (x y : ℕ) :
    Live x y ↔ x%2 + y%2 ≤ 1 ∧ Live (x/2) (y/2) := by
  unfold Live
  rw [digit]
  by_cases h : x%2 + y%2 ≤ 1
  · rw [show (x+y)/2=x/2+y/2 by omega]
    have h' : x%2 ≤ (x+y)%2 := by omega
    simp [h,h']
  · have h' : ¬ x%2 ≤ (x+y)%2 := by omega
    simp [h,h']

lemma smaller {x y : ℕ} (ok : Live x y) (pos : 0 < x+y) :
    ∃ a b, a ≤ x ∧ b ≤ y ∧ a+b+1 = x+y ∧ Live a b := by
  cases x with
  | zero =>
    cases y with
    | zero => omega
    | succ y => exact ⟨0,y,by omega,by omega,by omega,by simp [Live]⟩
  | succ x =>
    cases y with
    | zero => exact ⟨x,0,by omega,by omega,by omega,by simp [Live]⟩
    | succ y =>
      by_cases h : Live x (y+1)
      · exact ⟨x,y+1,by omega,by omega,by omega,h⟩
      refine ⟨x+1,y,by omega,by omega,by omega,?_⟩
      unfold Live at *
      rw [show x+1+(y+1) = x+y+1+1 by omega, Nat.choose_succ_succ] at ok
      rw [show x+1+y=x+y+1 by omega]
      rw [show x+(y+1)=x+y+1 by omega] at h
      change ((x+y+1).choose x + (x+y+1).choose (x+1)) % 2 = 1 at ok
      rw [Nat.add_mod] at ok
      omega

theorem shrink {x y d : ℕ} (ok : Live x y) (h : d ≤ x+y) :
    ∃ a b, a ≤ x ∧ b ≤ y ∧ a+b = d ∧ Live a b := by
  by_cases e : d = x+y
  · exact ⟨x,y,le_rfl,le_rfl,e.symm,ok⟩
  obtain ⟨a,b,ax,by',eq,ab⟩ := smaller ok (by omega)
  obtain ⟨u,v,ua,vb,sz,uv⟩ := shrink ab (d := d) (by omega)
  exact ⟨u,v,ua.trans ax,vb.trans by',sz,uv⟩
termination_by x+y

theorem ceiling (k x y : ℕ) (hx : x < 2^k) (hy : y < 2^k) (ok : Live x y) :
    x+y < 2^k := by
  induction k generalizing x y with
  | zero => simp only [pow_zero] at *; omega
  | succ k ih =>
    rw [pow_succ] at hx hy ⊢
    obtain ⟨h,h'⟩ := (halves x y).mp ok
    have := ih (x/2) (y/2) (by omega) (by omega) h'
    omega

lemma edge (k x y : ℕ) (eq : x+y+1 = 2^k) : Live x y := by
  induction k generalizing x y with
  | zero =>
    rw [pow_zero] at eq
    simp [Live, show x=0 by omega]
  | succ k ih =>
    rw [pow_succ] at eq
    exact (halves _ _).mpr ⟨by omega, ih _ _ (by omega)⟩

/-- The free capacities in the absence of a specified witness profile
    can attain every width up to the next power of two. -/
theorem attain (k n d : ℕ) (lo : n ≤ 2^k) (hi : 2^k < 2*n)
    (pos : 0 < d) (le : d ≤ 2^k) :
    ∃ a b, a < n ∧ b < n ∧ a+b+1 = d ∧ Live a b := by
  have ok := edge k (n-1) (2^k-n) (by omega)
  obtain ⟨a,b,ha,hb,sz,h⟩ := shrink ok (d := d-1) (by omega)
  exact ⟨a,b,by omega,by omega,by omega,h⟩

/-- No live cell in the rectangle has larger weight. -/
def Peak (X Y x y : ℕ) :=
  x ≤ X ∧ y ≤ Y ∧ Live x y ∧
    ∀ u v, u ≤ X → v ≤ Y → Live u v → u+v ≤ x+y

lemma peakHigh {X Y x y : ℕ} (p : Peak X Y x y) :
    Peak (X/2) (Y/2) (x/2) (y/2) := by
  obtain ⟨a,b,c,f⟩ := p
  obtain ⟨h,h'⟩ := (halves _ _).mp c
  refine ⟨by omega,by omega,h',?_⟩
  intro u v hu hv uv
  have up : Live (2*u) (2*v) := by
    rw [halves, show 2*u/2=u by omega, show 2*v/2=v by omega]
    exact ⟨by omega,uv⟩
  have := f (2*u) (2*v) (by omega) (by omega) up
  omega

lemma evenFull {X Y x y : ℕ} (p : Peak X Y x y) (e : (x+y)%2=0) :
    x = X ∧ y = Y := by
  obtain ⟨a,b,c,f⟩ := p
  obtain ⟨h,h'⟩ := (halves _ _).mp c
  constructor
  · by_contra z
    have up : Live (x+1) y := by
      rw [halves, show (x+1)/2=x/2 by omega]
      exact ⟨by omega,h'⟩
    have := f (x+1) y (by omega) b up
    omega
  · by_contra z
    have up : Live x (y+1) := by
      rw [halves, show (y+1)/2=y/2 by omega]
      exact ⟨by omega,h'⟩
    have := f x (y+1) a (by omega) up
    omega

/-- Neither the top coefficient of the restricted threshold nor
    summing over all choices of its free positions loses parity. -/
theorem symmetric {X Y x y : ℕ} (p : Peak X Y x y) :
    (x+y).choose X % 2 = 1 ∧
    ∀ m, x+y+1 ≤ m → m ≤ X+Y+1 → m.choose (x+y+1) % 2 = 1 := by
  by_cases e : (x+y)%2=0
  · obtain ⟨rfl,rfl⟩ := evenFull p e
    refine ⟨p.2.2.1,?_⟩
    intro m hm h
    rw [show m=x+y+1 by omega, Nat.choose_self]
  have q := peakHigh p
  have r := symmetric q
  have h := (halves _ _).mp p.2.2.1 |>.1
  constructor
  · rw [digit, show (x+y)/2=x/2+y/2 by omega]
    exact ⟨by omega,r.1⟩
  · intro m hm h'
    rw [digit, show (x+y+1)/2=x/2+y/2+1 by omega]
    exact ⟨by omega,r.2 _ (by omega) (by omega)⟩
termination_by x+y

/-- Enlarge a crossing interval to any intermediate width. -/
theorem extendWidth {x y X Y w : ℕ} (a : x ≤ X) (b : y ≤ Y)
    (h : x+y+1 ≤ w) (k : w ≤ X+Y+1) :
    ∃ u v, x ≤ u ∧ u ≤ X ∧ y ≤ v ∧ v ≤ Y ∧ u+v+1=w := by
  exact ⟨min X (w-y-1), w-1-min X (w-y-1), by omega, by omega,
         by omega, by omega, by omega⟩

/-- The two frozen quota estimates do not require central placement. -/
theorem reserves (a b D : ℤ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (lo : -b ≤ D) (hi : D ≤ a) :
    0 ≤ a-D ∧ a-D ≤ a+b ∧ a+(a-D) ≤ 2*(a+b) ∧
    0 ≤ b+D ∧ b+D ≤ a+b ∧ b+(b+D) ≤ 2*(a+b) := by omega

#print axioms shrink
#print axioms ceiling
#print axioms attain
#print axioms symmetric
#print axioms extendWidth
#print axioms reserves
end Seam
