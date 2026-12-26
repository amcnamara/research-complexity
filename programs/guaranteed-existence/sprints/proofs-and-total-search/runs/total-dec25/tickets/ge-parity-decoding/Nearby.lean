import Decode
import Zero

/-! A local restriction on answers with no paid pointer probes. -/

namespace Nearby
open Residual Pointers ZeroProbes Finset
open scoped Classical
variable {t : ℕ} {w u v d : Tag t} {x : Input t} {S : Finset (Fin t)}

/-- The two tags still differ after site i is removed. -/
def Apart (i : Fin t) (d u : Tag t) := ∃ j, i ≠ j ∧ d j ≠ u j

theorem apart_cases {i j : Fin t} (ij : i ≠ j) (h : d ≠ u) : Apart i d u ∨ Apart j d u := by
  obtain ⟨k,hk⟩ := Function.ne_iff.mp h
  by_cases e : i = k
  · exact Or.inr ⟨k, e ▸ Ne.symm ij,hk⟩
  exact Or.inl ⟨k,e,hk⟩

def bad (d : Tag t) (i : Fin t) : Q :=
  if d i = (fun _ => false) then 0 else (0,1)

theorem fails {i : Fin t} (h : readAt x d i = bad d i) : ¬ Valid x d := by
  intro ok
  have nz : ((0,1) : Q) ≠ 0 := by decide
  specialize ok i
  by_cases e : d i = (fun _ => false) <;> simp [h,bad,e,nz] at ok

theorem move (x : Input t) {i : Fin t} (a : Apart i d w) (b : Apart i d u) :
    ∃ y, SingleRow i y ∧ readAt y w = 0 ∧ readAt y u = 0 ∧
      readAt (x+y) d i = bad d i := by
  obtain ⟨j,hj,h⟩ := a
  obtain ⟨k,hk,g⟩ := b
  obtain ⟨l,hl⟩ := Function.ne_iff.mp h
  obtain ⟨m,hm⟩ := Function.ne_iff.mp g
  obtain ⟨y,hy,hw,hu,hd⟩ := separate w u d i j k l m hj hk hl hm (bad d i - readAt x d i)
  exact ⟨y,hy,hw,hu,by rw [read_add,hd,add_sub_cancel]⟩

/-- If both neighboring tags differ from d only at j, a single change
at i can preserve all three observations. -/
theorem together (x : Input t) {i j k : Fin t} (ij : i ≠ j) (ik : i ≠ k) (jk : j ≠ k)
    (hw : d k ≠ w k) (du : d ≠ u) (dv : d ≠ v)
    (hu : ¬ Apart j d u) (hv : ¬ Apart j d v) :
    ∃ y, SingleRow i y ∧ readAt y w = 0 ∧ readAt y u = 0 ∧ readAt y v = 0 ∧
      readAt (x+y) d i = bad d i := by
  have eu : d k = u k := Classical.byContradiction fun e => hu ⟨k,jk,e⟩
  have ev : d k = v k := Classical.byContradiction fun e => hv ⟨k,jk,e⟩
  obtain ⟨y,hy,au,av,hd⟩ :=
    move x ((apart_cases ij du).resolve_right hu) ((apart_cases ij dv).resolve_right hv)
  obtain ⟨l,hl⟩ := Function.ne_iff.mp hw
  let z := change i k l d (-readAt y w i)
  have hz : SingleRow i z := sparse _ _ _ _ _
  refine ⟨y+z,plus hy hz,?_,?_,?_,?_⟩
  · funext m
    by_cases e : m = i
    · simp [z,read_add,e,change_read i k ik,Ne.symm hl]
    · rw [other i m z hz e]
      simp [readAt,(hy m e).1,(hy m e).2]
  · funext m; simp [z,read_add,au,change_read i k ik,eu]
  · funext m; simp [z,read_add,av,change_read i k ik,ev]
  · rw [← add_assoc,read_add,hd]
    simp [z,change_read i k ik]

def Fixed (S : Finset (Fin t)) (w : Tag t) (x y : Input t) :=
  readAt x w = readAt y w ∧ ∀ i ∈ S, x.2 i = y.2 i

theorem shift {y : Input t} {z : Tag t} (h : readAt y z = 0) (x : Input t) :
    readAt x z = readAt (x+y) z := by funext i; simp [read_add,h]

theorem fixed {i : Fin t} {y : Input t} (hi : i ∉ S) (hy : SingleRow i y)
    (hw : readAt y w = 0) (x : Input t) : Fixed S w x (x+y) := by
  refine ⟨shift hw x,?_⟩
  intro l hl
  have e : l ≠ i := fun h => hi (h ▸ hl)
  simp [(hy l e).2]

theorem outside_two (k : Fin t) (h : S.card+2 < t) :
    ∃ i j, i ∉ S ∧ j ∉ S ∧ i ≠ k ∧ j ≠ k ∧ i ≠ j := by
  have free (T : Finset (Fin t)) (b : T.card < t) : ∃ i, i ∉ T := by
    by_contra no
    have hle : (univ : Finset (Fin t)).card ≤ T.card :=
      card_le_card fun i _ => Classical.byContradiction fun e => no ⟨i,e⟩
    simp at hle
    omega
  have h1 := card_insert_le k S
  obtain ⟨i,hi⟩ := free (insert k S) (by omega)
  have h2 := card_insert_le i (insert k S)
  obtain ⟨j,hj⟩ := free (insert i (insert k S)) (by omega)
  simp only [mem_insert,not_or] at hi hj
  exact ⟨i,j,hi.2,hj.2.2,hi.1,hj.2.1,Ne.symm hj.1⟩

/-- With two independently testable reciprocal pointers, each change
forces equality. Their sum then forces equality at the original input. -/
theorem nearby (f g : Input t → ℤ) (hf : ∀ x y, readAt x u = readAt y u → f x = f y)
    (hg : ∀ x y, readAt x v = readAt y v → g x = g y)
    (big : S.card+2 < t)
    (agree : ∀ y, Fixed S w x y → ¬ Valid y d → f y = g y)
    (nz : f x ≠ g x) : d ∈ ({w,u,v} : Finset (Tag t)) := by
  by_contra no
  simp only [mem_insert,mem_singleton,not_or] at no
  obtain ⟨k,hk⟩ := Function.ne_iff.mp no.1
  obtain ⟨i,j,hi,hj,ik,jk,ij⟩ := outside_two k big
  have twoRows (a b : Fin t) (ha : a ∉ S) (hb : b ∉ S)
      (ak : a ≠ k) (bk : b ≠ k) (ab : a ≠ b)
      (au : Apart a d u) (bv : Apart b d v) : False := by
    obtain ⟨y,hy,yw,yu,yd⟩ := move x (w := w) ⟨k,ak,hk⟩ au
    obtain ⟨z,hz,zw,zv,zd⟩ := move x (w := w) ⟨k,bk,hk⟩ bv
    have xy := fixed ha hy yw x
    have xz := fixed hb hz zw x
    have xyz := fixed hb hz zw (x+y)
    have h1 := agree _ xy (fails yd)
    have h2 := agree _ xz (fails zd)
    have h3 := agree (x+y+z)
      ⟨xy.1.trans xyz.1,fun l hl => (xy.2 l hl).trans (xyz.2 l hl)⟩
      (fails ((other b a z hz ab (x+y) d).trans yd))
    have h4 := hf x _ (shift yu x)
    have h5 := hg x _ (shift zv x)
    have h6 := hf (x+z) _ (shift yu (x+z))
    rw [add_right_comm x z y] at h6
    have h7 := hg (x+y) _ (shift zv (x+y))
    exact nz (by omega)
  have oneRow (a b : Fin t) (ha : a ∉ S)
      (ak : a ≠ k) (bk : b ≠ k) (ab : a ≠ b)
      (bu : ¬ Apart b d u) (bv : ¬ Apart b d v) : False := by
    obtain ⟨y,hy,yw,yu,yv,yd⟩ :=
      together x ab ak bk hk no.2.1 no.2.2 bu bv
    exact nz ((hf _ _ (shift yu x)).trans
      ((agree _ (fixed ha hy yw x) (fails yd)).trans (hg _ _ (shift yv x)).symm))
  by_cases ai : Apart i d u
  · by_cases bj : Apart j d v
    · exact twoRows i j hi hj ik jk ij ai bj
    have bi := (apart_cases ij no.2.2).resolve_right bj
    by_cases aj : Apart j d u
    · exact twoRows j i hj hi jk ik (Ne.symm ij) aj bi
    exact oneRow i j hi ik jk ij aj bj
  have aj := (apart_cases ij no.2.1).resolve_left ai
  by_cases bi : Apart i d v
  · exact twoRows j i hj hi jk ik (Ne.symm ij) aj bi
  exact oneRow j i hj jk ik (Ne.symm ij) ai bi

#print axioms Nearby.nearby
end Nearby
