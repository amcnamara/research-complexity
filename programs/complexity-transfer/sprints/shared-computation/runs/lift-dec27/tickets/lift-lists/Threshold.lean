import Port
import Pair

/- Finite lists, one per coordinate and sign. The construction here uses
   two coordinates per chosen equation. The sharper edge cover is in lists.md. -/
namespace ListThreshold
open ListPort ListPair

abbrev Short (J : Type) (t : Nat) := {L : List J // L.length ≤ t}

variable {I J M : Type} {R : Word I → J → Prop} {t : Nat}

def miss (R : Word I → J → Prop) (L : Short J t) (z : Word I) : Prop :=
  ∀ j ∈ L.val, ¬ R z j

def profile (R : Word I → J → Prop) (L : Bool → Short J t) : Bad I :=
  fun s => miss R (L s)

def Cover (R : Word I → J → Prop) (t : Nat) : Prop :=
  ∃ L : Short J t, ¬ ∃ z, miss R L z

def Possible (R : Word I → J → Prop) (t : Nat) (M : Type) : Prop :=
  ∃ (K : Type) (ks : List K) (L : K → Bool → Short J t)
    (P : K → (I → M) → Bool) (Q : K → (I → M → Bool) → Bool),
    (∀ k, Sound (profile R (L k)) (P k) (Q k)) ∧
    ∀ a b, ∃ k ∈ ks, Q k b ≠ P k a

theorem one (h : Cover R t) : Possible R t M := by
  obtain ⟨L,hL⟩ := h
  refine ⟨Unit,[()],fun _ _ => L,fun _ _ => true,fun _ _ => false,?_,?_⟩
  · intro k a b bad
    exact (hL ⟨_,bad⟩).elim
  · intro a b
    exact ⟨(),by simp,by simp⟩

theorem lives (h : ¬ Cover R t) (L : Bool → Short J t) : Live (profile R L) :=
  fun s => Classical.byContradiction (fun hn => h ⟨L s,hn⟩)

theorem three_iff (u : M) (three : ∀ x y : M, ∃ w, x ≠ w ∧ y ≠ w) :
    Possible R t M ↔ Cover R t := by
  classical
  refine ⟨?_,one⟩
  rintro ⟨K,ks,L,P,Q,valid,sep⟩
  apply Classical.byContradiction
  intro hn
  obtain ⟨v,hv,_⟩ := three u u
  let b : I → M → Bool := fun _ w => if w = u then true else false
  let a : I → M := fun _ => u
  obtain ⟨k,_,ne⟩ := sep a b
  have live := lives hn (L k)
  obtain ⟨x,hx⟩ := live (P k a)
  let r := fun i => if x i then u else v
  have wr : ListPort.read r b = x := by
    funext i
    cases e : x i <;> simp [ListPort.read,r,b,e,Ne.symm hv]
  have hp := large three live (link_iff.mp ⟨Q k,valid k⟩) r a
  exact ne ((valid k r b (by rw [hp,wr]; exact hx)).trans hp)

structure Comparison (R : Word I → J → Prop) (t : Nat) where
  L : Bool → Short J t
  i : I
  j : I
  x : Word I
  live : Live (profile R L)
  hx : profile R L true x
  hi : Opp (profile R L) i
  hj : Opp (profile R L) j

def Fits (e : Comparison R t) (z : Word I) : Prop :=
  z e.i = z e.j ↔ e.x e.i = e.x e.j

def Conflict (R : Word I → J → Prop) (t : Nat) : Prop :=
  ∀ z, ∃ e : Comparison R t, ¬ Fits e z

theorem necessary (allI : List I) (full : ∀ i, i ∈ allI)
    (ok : Possible R t Bool) (hn : ¬ Cover R t) : Conflict R t := by
  classical
  obtain ⟨K,ks,L,P,Q,valid,sep⟩ := ok
  intro z
  apply Classical.byContradiction
  intro no
  obtain ⟨k,_,ne⟩ := sep z (fun _ u => u)
  have live := lives hn (L k)
  apply ne
  apply ListPort.identity live allI full (valid k)
  intro x hx i j hi hj
  exact Classical.byContradiction (fun bad =>
    no ⟨⟨L k,i,j,x,live,hx,hi,hj⟩,bad⟩)

def rowBit (e : Comparison R t) (a : Word I) : Bool := a e.i ^^ a e.j

def colBit (e : Comparison R t) (pol : Bool) (b : I → Bool → Bool) : Bool :=
  col pol (e.x e.i) (e.x e.j) (b e.i) (b e.j)

def signedList (e : Comparison R t) (pol s : Bool) : Short J t :=
  e.L (decide (pol = s))

private theorem fixed (e : Comparison R t) {k : I} (hk : Opp (profile R e.L) k)
    (pol s : Bool) {y : Word I} (hm : profile R (signedList e pol) s y) :
    y k = pat pol s (e.x k) := by
  change profile R e.L (decide (pol = s)) y at hm
  unfold pat
  split
  · next h =>
    simp only [h,decide_true] at hm
    obtain ⟨w,hw⟩ := e.live false
    have h₁ := hk y w hm hw
    have h₂ := hk e.x w e.hx hw
    cases a : y k <;> cases b : e.x k <;> cases c : w k <;>
      simp [a,b,c] at h₁ h₂ ⊢
  · next h =>
    simp only [h,decide_false] at hm
    have h₁ := hk e.x y e.hx hm
    cases a : y k <;> cases b : e.x k <;> simp [a,b] at h₁ ⊢

theorem validPort (e : Comparison R t) (pol : Bool) :
    Sound (profile R (signedList e pol)) (rowBit e) (colBit e pol) := by
  intro a b hm
  exact localSound _ _ _ _ _ _ _ (fixed e e.hi _ _ hm) (fixed e e.hj _ _ hm)

private theorem parity (u v r s a c : Bool)
    (h : ((u ^^ r) ^^ (v ^^ s)) = (a ^^ c)) :
    ((a ^^ r) = (c ^^ s) ↔ u = v) := by
  cases u <;> cases v <;> cases r <;> cases s <;> cases a <;> cases c <;>
    simp at h ⊢

theorem agreement (e : Comparison R t) (a : Word I) (b : I → Bool → Bool)
    (h : ∀ pol, colBit e pol b = rowBit e a) :
    Fits e (fun i => a i ^^ b i false) := by
  have both : b e.i false ≠ b e.i true ∧ b e.j false ≠ b e.j true := by
    have eq := (h true).trans (h false).symm
    exact ⟨fun he => duplicate _ _ _ _ (.inl he) eq,
           fun he => duplicate _ _ _ _ (.inr he) eq⟩
  have eq := h true
  unfold colBit rowBit at eq
  rw [mixed _ _ _ _ _ both.1 both.2] at eq
  exact parity _ _ _ _ _ _ eq

theorem sufficient (allW : List (Word I)) (full : ∀ z, z ∈ allW)
    (h : Conflict R t) : Possible R t Bool := by
  classical
  let E := fun z => Classical.choose (h z)
  refine ⟨Word I × Bool, allW.flatMap (fun z => [(z,true),(z,false)]),
    fun k => signedList (E k.1) k.2,fun k => rowBit (E k.1),
    fun k => colBit (E k.1) k.2,fun k => validPort _ _,?_⟩
  intro a b
  let z := fun i => a i ^^ b i false
  apply Classical.byContradiction
  intro none
  apply Classical.choose_spec (h z)
  apply agreement (E z) a b
  intro pol
  have mem : (z,pol) ∈ allW.flatMap (fun w => [(w,true),(w,false)]) := by
    apply List.mem_flatMap.mpr
    exact ⟨z,full z,by cases pol <;> simp⟩
  exact Classical.byContradiction (fun ne => none ⟨(z,pol),mem,ne⟩)

theorem binary_iff (allI : List I) (fullI : ∀ i, i ∈ allI)
    (allW : List (Word I)) (fullW : ∀ z, z ∈ allW) :
    Possible R t Bool ↔ Cover R t ∨ Conflict R t := by
  constructor
  · intro h
    by_cases e : Cover R t
    · exact Or.inl e
    · exact Or.inr (necessary allI fullI h e)
  · exact fun h => h.elim one (sufficient allW fullW)

#print axioms three_iff
#print axioms necessary
#print axioms validPort
#print axioms agreement
#print axioms sufficient
#print axioms binary_iff
end ListThreshold
