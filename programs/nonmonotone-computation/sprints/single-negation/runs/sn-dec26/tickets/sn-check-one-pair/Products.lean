import Std

/- Prime column counts and the AND test for two supply modes.
   "old" is the old column family. "side" consists of columns
   with a representative having at least one sibling proof.
   A mixed proof has tag none. A pure proof has tag some i. -/
namespace PairColumns
variable {A B X Y : Type}
abbrev Family (A : Type) := (A → Prop) → Prop
def sub (U V : A → Prop) := ∀ a, U a → V a
def prime (F : Family A) (U : A → Prop) :=
  F U ∧ ∃ x, U x ∧ ∀ V, F V → V x → sub V U → sub U V
def parts (F : Family A) :=
  ∀ U, F U → ∀ x, U x → ∃ V, prime F V ∧ V x ∧ sub V U

-- A column available only at a hole below ORs contains every column.
def maximum (old side : Family A) :=
  ∀ U, old U → ¬side U → ∀ V, old V → sub V U

theorem available {old side : Family A} (mx : maximum old side)
    {U V : A → Prop} (u : old U) (v : old V) (sv : side V)
    (inc : sub U V) : side U := by
  by_cases h : side U
  · exact h
  · have eq : U = V := funext fun x => propext ⟨inc x, mx U u h V v x⟩
    rwa [eq]

def lift (base : X → A) (tag : X → Option Bool) (U : A → Prop)
    (m : Bool → Prop) (x : X) :=
  U (base x) ∧ ∃ i, tag x = some i ∧ m i

def single (base : X → A) (tag : X → Option Bool) (U : A → Prop) (i : Bool) :=
  lift base tag U (fun j => j = i)

-- These are only assumptions about the family maps, independent of
-- how many actual proofs lift a given old proof.
def singles (base : X → A) (tag : X → Option Bool) (side : Family A) (new : Family X) :=
  ∀ U, side U → ∀ i, new (single base tag U i)

theorem shape (base : X → A) (tag : X → Option Bool)
    (old side : Family A) (new : Family X) (mx : maximum old side)
    (dec : parts old) (give : singles base tag side new)
    (origin : ∀ D, new D → (∃ x, D x) → ∃ U m,
      old U ∧ (¬side U → ∀ i, m i) ∧ D = lift base tag U m)
    (D : X → Prop) (pd : prime new D) :
    ∃ P, prime old P ∧
      ((side P ∧ ∃ i, D = single base tag P i) ∨
       (¬side P ∧ D = lift base tag P (fun _ => True))) := by
  obtain ⟨hd, x, hx, minimal⟩ := pd
  obtain ⟨U,m,hU,allm,rfl⟩ := origin D hd ⟨x,hx⟩
  obtain ⟨a,i,hi,mi⟩ := hx
  obtain ⟨P,hP,b,inc⟩ := dec U hU (base x) a
  refine ⟨P,hP,?_⟩
  by_cases s : side P
  · have small : sub (single base tag P i) (lift base tag U m) := by
      rintro y ⟨py,j,hj,rfl⟩
      exact ⟨inc _ py, j, hj, mi⟩
    have back := minimal _ (give P s i) ⟨b,i,hi,rfl⟩ small
    exact .inl ⟨s,i,funext fun y => propext ⟨back y,small y⟩⟩
  · have eq : U = P := funext fun y => propext ⟨mx P hP.1 s U hU y,inc y⟩
    subst U
    have e : m = (fun _ => True) := funext fun j => propext ⟨fun _ => trivial,fun _ => allm s j⟩
    exact .inr ⟨s,by rw [e]⟩

def cover (L : Family A) (R : Family B) (K : A → B → Prop) :=
  ∀ a b, K a b → ∃ U V, prime L U ∧ prime R V ∧ U a ∧ V b ∧
    ∀ x y, U x → V y → K x y

def tagged (f : X → A) (g : Y → B) (t : X → Option Bool) (u : Y → Option Bool)
    (K : A → B → Prop) (m : Bool → Prop) (x : X) (y : Y) :=
  K (f x) (g y) ∧ ∃ i, t x = some i ∧ u y = some i ∧ m i

-- Both children can be the same physical gate. Each slice fixes an
-- actual sibling proof, so the corresponding exterior has a sibling.
theorem passing (L LS : Family A) (R RS : Family B) (L' : Family X) (R' : Family Y)
    (f : X → A) (g : Y → B) (t : X → Option Bool) (u : Y → Option Bool)
    (K : A → B → Prop) (m : Bool → Prop)
    (left : maximum L LS) (right : maximum R RS)
    (sliceL : ∀ b, L (fun a => K a b) ∧ LS (fun a => K a b))
    (sliceR : ∀ a, R (K a) ∧ RS (K a))
    (giveL : singles f t LS L') (giveR : singles g u RS R')
    (decL : parts L') (decR : parts R') (ok : cover L R K) :
    cover L' R' (tagged f g t u K m) := by
  rintro x y ⟨h,i,tx,uy,mi⟩
  obtain ⟨U,V,pU,pV,hx,hy,rect⟩ := ok _ _ h
  have l := available left pU.1 (sliceL _).1 (sliceL _).2 (fun a ha => rect a _ ha hy)
  have r := available right pV.1 (sliceR _).1 (sliceR _).2 (fun b hb => rect _ b hx hb)
  obtain ⟨W,pW,xw,iw⟩ := decL _ (giveL U l i) x ⟨hx,i,tx,rfl⟩
  obtain ⟨Z,pZ,yz,iz⟩ := decR _ (giveR V r i) y ⟨hy,i,uy,rfl⟩
  refine ⟨W,Z,pW,pZ,xw,yz,?_⟩
  intro v w hv hw
  obtain ⟨a,j,tj,rfl⟩ := iw v hv
  obtain ⟨b,k,uk,rfl⟩ := iz w hw
  exact ⟨rect _ _ a b, k, tj, uk, mi⟩

#print axioms available
#print axioms shape
#print axioms passing
end PairColumns
